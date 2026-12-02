# models/inference.py
import numpy as np
import cv2
from PIL import Image
import io
import tensorflow as tf
from config import Config
from utils.fracture_analysis import analyze_fractures_advanced


class BoneAnalyzer:
    def __init__(self, model_ternary, model_upper, model_lower):
        self.model_ternary = model_ternary
        self.model_upper = model_upper
        self.model_lower = model_lower

    def analyze_image(self, image_bytes):
        """
        Pipeline unificado de análisis (celdas 11-13)
        """
        try:
            # PASO 1: Clasificación ternaria
            region_result = self._classify_region(image_bytes)

            if region_result['confidence'] < Config.CONFIDENCE_THRESHOLD:
                return {
                    'status': 'rejected',
                    'reason': f"Confianza baja ({region_result['confidence']:.2%} < {Config.CONFIDENCE_THRESHOLD:.0%})"
                }

            if region_result['region'] == 'other':
                return {
                    'status': 'rejected',
                    'reason': 'Región no soportada (solo upper/lower)'
                }

            # PASO 2: Segmentación
            segmentation_result = self._segment_bones(
                image_bytes,
                region_result['region']
            )

            # PASO 3: Análisis de fracturas
            fracture_result = analyze_fractures_advanced(
                segmentation_result['mask'],
                segmentation_result['detected_bones'],
                region_result['region']
            )

            # PASO 4: Generar reporte
            return {
                'status': 'success',
                'region_analysis': region_result,
                'segmentation': segmentation_result,
                'fracture_analysis': fracture_result,
                'clinical_recommendation': self._generate_recommendation(fracture_result)
            }

        except Exception as e:
            return {
                'status': 'error',
                'reason': str(e)
            }

    def _classify_region(self, image_bytes):
        """PASO 1: Clasificar región (upper/lower/other)"""
        img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        img = img.resize(Config.IMG_SIZE_CLASSIFIER)
        img_array = np.array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        predictions = self.model_ternary.predict(img_array, verbose=0)[0]

        class_names = ['upper', 'lower', 'other']
        predicted_idx = np.argmax(predictions)

        return {
            'region': class_names[predicted_idx],
            'confidence': float(predictions[predicted_idx]),
            'probabilities': {
                'upper': float(predictions[0]),
                'lower': float(predictions[1]),
                'other': float(predictions[2])
            }
        }

    def _segment_bones(self, image_bytes, region):
        """PASO 2: Segmentación con SegNet"""
        model = self.model_upper if region == 'upper' else self.model_lower
        bone_names = Config.BONE_NAMES_SPANISH_UPPER if region == 'upper' else Config.BONE_NAMES_SPANISH_LOWER

        # Cargar y preprocesar imagen
        img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        original_img = np.array(img)
        img_resized = img.resize(Config.IMG_SIZE_SEGNET)
        img_array = np.array(img_resized) / 255.0
        img_batch = np.expand_dims(img_array, axis=0)

        # Predicción
        predictions = model.predict(img_batch, verbose=0)
        pred_mask = np.argmax(predictions[0], axis=-1)

        # Resize mask to original size
        pred_mask_resized = np.array(
            Image.fromarray(pred_mask.astype(np.uint8)).resize(
                original_img.shape[1::-1],  # (width, height)
                resample=Image.NEAREST
            )
        )

        # Identificar huesos detectados
        detected_bones = self._identify_bones(pred_mask_resized, bone_names)

        return {
            'mask': pred_mask_resized.tolist(),  # Convertir a lista para JSON
            'detected_bones': detected_bones,
            'mask_shape': pred_mask_resized.shape
        }

    def _identify_bones(self, mask, bone_names):
        """Identificar huesos en la máscara"""
        unique_classes = np.unique(mask)
        total_pixels = mask.size

        detected = []
        for class_id in unique_classes:
            if class_id in [0, 2]:  # Skip background
                continue

            pixel_count = np.sum(mask == class_id)
            percentage = (pixel_count / total_pixels) * 100

            if percentage > Config.FRACTURE_THRESHOLD:
                bone_name = bone_names.get(int(class_id), f"Clase_{class_id}")
                detected.append({
                    'id': int(class_id),
                    'name': bone_name,
                    'coverage': float(percentage)
                })

        # Ordenar por cobertura
        detected.sort(key=lambda x: x['coverage'], reverse=True)
        return detected

    def _generate_recommendation(self, fracture_result):
        """Generar recomendación clínica"""
        if fracture_result['total_fractures'] == 0:
            return "No se detectaron fracturas evidentes. Correlacionar con clínica del paciente."

        if fracture_result['requires_immediate_attention']:
            return " ATENCIÓN MÉDICA URGENTE REQUERIDA. Fracturas mayores detectadas que requieren evaluación ortopédica inmediata."

        if fracture_result['microfractures'] > 0:
            return "Microfracturas detectadas. Se recomienda TC de alta resolución para confirmación y seguimiento clínico cercano."

        return "Fracturas detectadas. Evaluación ortopédica recomendada."