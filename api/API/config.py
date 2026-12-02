# config.py
import os


class Config:
    # Modelos en HuggingFace
    HF_MODEL_TERNARY = "c4l3bq5/bone-ternary-classifier"
    HF_MODEL_UPPER = "c4l3bq5/bone-segnet-upper"
    HF_MODEL_LOWER = "c4l3bq5/bone-segnet-lower"

    # Tamaños de imagen
    IMG_SIZE_CLASSIFIER = (224, 224)
    IMG_SIZE_SEGNET = (128, 128)

    # Umbrales
    CONFIDENCE_THRESHOLD = 0.70
    FRACTURE_THRESHOLD = 0.05

    # Clases
    NUM_CLASSES_UPPER = 42
    NUM_CLASSES_LOWER = 35

    # Diccionarios de nombres (de tu celda 1)
    BONE_NAMES_SPANISH_UPPER = {
        0: 'Región genérica', 1: 'Brazo completo', 2: 'Fondo', 3: 'Cúbito', 4: 'Articulación del codo',
        5: 'Escafoides', 6: 'Falange distal del anular', 7: 'Falange distal del índice',
        8: 'Falange distal del medio', 9: 'Falange distal del meñique', 10: 'Falange distal del pulgar',
        11: 'Falange media del anular', 12: 'Falange media del índice', 13: 'Falange media del medio',
        14: 'Falange media del meñique', 15: 'Falange proximal del anular',
        16: 'Falange proximal del índice', 17: 'Falange proximal del medio',
        18: 'Falange proximal del meñique', 19: 'Falange proximal del pulgar',
        20: 'Ganchoso', 21: 'Hueso grande', 22: 'Mano completa', 23: 'Húmero',
        24: 'Línea de fractura', 25: 'Luxación cúbito - Barton', 26: 'Luxación cúbito - Galeazzi',
        27: 'Metacarpiano del anular (4to)', 28: 'Metacarpiano del índice (2do)',
        29: 'Metacarpiano del medio (3ro)', 30: 'Metacarpiano del meñique (5to)',
        31: 'Metacarpiano del pulgar (1ro)', 32: 'Piramidal', 33: 'Pisiforme', 34: 'Radio',
        35: 'Fractura Barton del radio', 36: 'Fractura Colles del radio',
        37: 'Fractura Galeazzi del radio', 38: 'Fractura Smith del radio',
        39: 'Semilunar', 40: 'Trapecio', 41: 'Trapezoide'
    }

    BONE_NAMES_SPANISH_LOWER = {
        0: 'Región genérica', 1: 'Astrágalo', 2: 'Fondo', 3: 'Calcáneo', 4: 'Cúbito',
        5: 'Cuboides', 6: 'Cuneiforme A', 7: 'Cuneiforme B', 8: 'Cuneiforme C',
        9: 'Escafoides del pie', 10: 'Falange distal del 4to dedo',
        11: 'Falange distal del Hallux (1er dedo)', 12: 'Falange distal del meñique del pie (5to dedo)',
        13: 'Falange distal del 2do dedo', 14: 'Falange distal del 3er dedo',
        15: 'Falange media del 4to dedo', 16: 'Falange media del meñique del pie (5to dedo)',
        17: 'Falange media del 2do dedo', 18: 'Falange media del 3er dedo',
        19: 'Falange proximal del 4to dedo', 20: 'Falange proximal del Hallux (1er dedo)',
        21: 'Falange proximal del meñique del pie (5to dedo)', 22: 'Falange proximal del 2do dedo',
        23: 'Falange proximal del 3er dedo', 24: 'Fémur', 25: 'Línea de fractura',
        26: 'Metatarso del 4to dedo', 27: 'Metatarso del Hallux (1er dedo)',
        28: 'Metatarso del meñique del pie (5to dedo)', 29: 'Metatarso del 2do dedo',
        30: 'Metatarso del 3er dedo', 31: 'Peroné', 32: 'Rótula', 33: 'Tibia',
        34: 'Tibia Tillaux (fractura)'
    }

    FRACTURE_TYPES = {
        'tillaux': {'region': 'lower', 'bone': 'tibia', 'age_group': 'adolescent'},
        'galeazzi': {'region': 'upper', 'bone': 'radio', 'severity': 'high'},
        'colles': {'region': 'upper', 'bone': 'radio', 'severity': 'moderate'},
        'smith': {'region': 'upper', 'bone': 'radio', 'severity': 'moderate'},
        'barton': {'region': 'upper', 'bone': 'radio', 'severity': 'high'},
        'osgood_schlatter': {'region': 'lower', 'bone': 'tibia', 'age_group': 'adolescent'},
        'epifisiolisis': {'region': 'both', 'bone': 'epifisis', 'age_group': 'adolescent'}
    }