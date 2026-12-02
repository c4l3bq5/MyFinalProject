# main.py (continuación)
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from contextlib import asynccontextmanager
from models.loader import get_model_loader
from models.inference import BoneAnalyzer

# Variable global para el analizador
bone_analyzer = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    global bone_analyzer
    print(" Iniciando API de Análisis Óseo...")
    loader = get_model_loader()
    models = loader.get_models()
    bone_analyzer = BoneAnalyzer(*models)
    print(" API lista para recibir imágenes\n")

    yield

    # Shutdown
    print(" Cerrando API...")


# Crear app con lifespan
app = FastAPI(
    title="Bone Analysis API",
    version="1.0.0",
    lifespan=lifespan
)

# CORS para Flutter
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "message": "Bone Analysis API v1.0",
        "status": "online",
        "endpoints": {
            "health": "/health",
            "analyze": "/analyze (POST)"
        }
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "models_loaded": bone_analyzer is not None
    }


@app.post("/analyze")
async def analyze_xray(image: UploadFile = File(...)):
    """
    Endpoint principal: Analiza radiografía y detecta fracturas

    Returns:
        - status: 'success', 'rejected', 'error'
        - region_analysis: clasificación upper/lower/other
        - segmentation: huesos detectados
        - fracture_analysis: fracturas encontradas
        - clinical_recommendation: recomendación médica
    """
    try:
        # Validar tipo de archivo
        if not image.content_type.startswith('image/'):
            raise HTTPException(
                status_code=400,
                detail="El archivo debe ser una imagen"
            )

        # Leer imagen
        image_bytes = await image.read()

        # Validar tamaño (máx 10MB)
        if len(image_bytes) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=400,
                detail="La imagen es muy grande (máx 10MB)"
            )

        # Analizar con el pipeline
        result = bone_analyzer.analyze_image(image_bytes)

        return result

    except HTTPException as he:
        raise he
    except Exception as e:
        print(f" Error en análisis: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Error interno: {str(e)}"
        )


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )