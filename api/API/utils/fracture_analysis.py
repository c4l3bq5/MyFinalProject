# utils/fracture_analysis.py (SIN scipy ni scikit-image)
import numpy as np
import cv2
from config import Config


def analyze_fractures_advanced(pred_mask, detected_bones, region):
    """
    Análisis de fracturas SIN dependencias de scipy/scikit-image
    """
    # Convertir mask de lista a numpy si es necesario
    if isinstance(pred_mask, list):
        pred_mask = np.array(pred_mask)

    bone_names = Config.BONE_NAMES_SPANISH_UPPER if region == 'upper' else Config.BONE_NAMES_SPANISH_LOWER

    fracture_keywords = ['fractura', 'linea', 'colles', 'smith',
                         'galeazzi', 'barton', 'tillaux']
    luxation_keywords = ['luxacion', 'luxación', 'dislocation']

    fractured_analysis = []

    # Separar fracturas/luxaciones de huesos normales
    fracture_detections = []
    luxation_detections = []
    bone_detections = []

    for bone_info in detected_bones:
        class_id = bone_info['id']
        bone_name = bone_info['name']
        percentage = bone_info['coverage']

        is_luxation = any(kw in bone_name.lower() for kw in luxation_keywords)
        is_fracture = any(kw in bone_name.lower() for kw in fracture_keywords)

        if is_luxation:
            luxation_detections.append((class_id, bone_name, percentage))
        elif is_fracture:
            fracture_detections.append((class_id, bone_name, percentage))
        else:
            bone_detections.append((class_id, bone_name, percentage))

    # CASO 1: Fracturas explícitas detectadas por SegNet
    for frac_id, frac_name, frac_pct in fracture_detections:
        fracture_mask = (pred_mask == frac_id).astype(np.uint8)

        # Análisis morfológico con OpenCV
        contours, _ = cv2.findContours(fracture_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if contours:
            main_contour = max(contours, key=cv2.contourArea)
            arc_length = cv2.arcLength(main_contour, False)
            area = cv2.contourArea(main_contour)

            # Bounding box de la fractura
            x, y, w, h = cv2.boundingRect(main_contour)

            # Clasificar tipo de fractura
            fracture_info = classify_fracture_type(frac_name, arc_length, area)

            fractured_analysis.append({
                'type': 'FRACTURE',
                'source': 'SEGNET_DIRECT',
                'fracture_class_id': int(frac_id),
                'fracture_name': frac_name,
                'affected_bone': fracture_info['affected_bone'],
                'description': fracture_info['classification'],
                'fracture_type': fracture_info,
                'fracture_bbox': [int(x), int(y), int(w), int(h)],
                'measurements': {
                    'length_mm': float(arc_length * 0.2),
                    'area_mm2': float(area * 0.04),
                    'coverage_percentage': float(frac_pct)
                }
            })

    # CASO 2: Luxaciones detectadas
    for lux_id, lux_name, lux_pct in luxation_detections:
        luxation_mask = (pred_mask == lux_id).astype(np.uint8)

        contours, _ = cv2.findContours(luxation_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if contours:
            main_contour = max(contours, key=cv2.contourArea)
            x, y, w, h = cv2.boundingRect(main_contour)

            fractured_analysis.append({
                'type': 'LUXATION',
                'source': 'SEGNET_DIRECT',
                'luxation_class_id': int(lux_id),
                'luxation_name': lux_name,
                'affected_bone': lux_name.split('-')[0].strip() if '-' in lux_name else lux_name,
                'description': f'Luxación: {lux_name}',
                'fracture_bbox': [int(x), int(y), int(w), int(h)],
                'fracture_type': {
                    'classification': 'Luxación',
                    'management': 'Reducción urgente + inmovilización',
                    'stability': 'inestable',
                    'is_major': True
                }
            })

    # CASO 3: Análisis heurístico simplificado (sin skeletonize)
    for bone_id, bone_name, bone_pct in bone_detections:
        bone_mask = (pred_mask == bone_id).astype(np.uint8)

        if np.sum(bone_mask) < 100:
            continue

        try:
            # Detectar discontinuidades con operaciones morfológicas básicas
            kernel = np.ones((5, 5), np.uint8)
            eroded = cv2.erode(bone_mask, kernel, iterations=2)

            # Contar regiones conectadas
            num_labels, labels = cv2.connectedComponents(eroded)

            # Si hay múltiples componentes, posible fractura
            if num_labels > 2:  # > 2 porque background es 0
                # Calcular centroides
                component_centroids = []
                for i in range(1, num_labels):
                    component_mask = (labels == i).astype(np.uint8)
                    moments = cv2.moments(component_mask)
                    if moments['m00'] > 0:
                        cx = int(moments['m10'] / moments['m00'])
                        cy = int(moments['m01'] / moments['m00'])
                        component_centroids.append((cx, cy))

                if len(component_centroids) >= 2:
                    # Calcular distancia mínima entre componentes
                    min_dist = float('inf')
                    for i in range(len(component_centroids)):
                        for j in range(i + 1, len(component_centroids)):
                            dist = np.sqrt(
                                (component_centroids[i][0] - component_centroids[j][0]) ** 2 +
                                (component_centroids[i][1] - component_centroids[j][1]) ** 2
                            )
                            if dist < min_dist:
                                min_dist = dist
                                gap_x = (component_centroids[i][0] + component_centroids[j][0]) // 2
                                gap_y = (component_centroids[i][1] + component_centroids[j][1]) // 2

                    # Microfractura
                    if 5 < min_dist < 30:
                        padding = 20

                        fractured_analysis.append({
                            'type': 'FRACTURE',
                            'source': 'HEURISTIC_MICROFRACTURE',
                            'affected_bone': bone_name,
                            'affected_bone_id': int(bone_id),
                            'description': f'Microfractura sospechada en {bone_name}',
                            'fracture_bbox': [
                                max(0, int(gap_x - padding)),
                                max(0, int(gap_y - padding)),
                                padding * 2,
                                padding * 2
                            ],
                            'fracture_type': {
                                'classification': 'Microfractura (sospecha)',
                                'management': 'TC de alta resolución recomendada',
                                'stability': 'probablemente_estable',
                                'is_major': False
                            },
                            'measurements': {
                                'gap_distance_mm': float(min_dist * 0.2),
                                'num_fragments': int(num_labels - 1)
                            },
                            'confidence': 'media'
                        })
        except Exception:
            pass

    # Resumen
    major_count = len([f for f in fractured_analysis if f.get('fracture_type', {}).get('is_major', True)])
    micro_count = len([f for f in fractured_analysis if not f.get('fracture_type', {}).get('is_major', True)])

    return {
        'total_fractures': len(fractured_analysis),
        'major_fractures': major_count,
        'microfractures': micro_count,
        'fractures': fractured_analysis,
        'requires_immediate_attention': major_count > 0
    }


def classify_fracture_type(fracture_name, arc_length, area):
    """
    Clasificación detallada del tipo de fractura
    """
    frac_lower = fracture_name.lower()

    if 'colles' in frac_lower:
        return {
            'classification': 'Fractura de Colles',
            'affected_bone': 'Radio',
            'mechanism': 'Caída con mano extendida',
            'deformity': 'Dorso de tenedor',
            'management': 'Reducción cerrada + yeso 4-6 semanas',
            'stability': 'estable' if arc_length < 40 else 'inestable',
            'is_major': True
        }
    elif 'smith' in frac_lower:
        return {
            'classification': 'Fractura de Smith',
            'affected_bone': 'Radio',
            'mechanism': 'Caída sobre dorso de mano',
            'deformity': 'Pala de jardín',
            'management': 'Frecuentemente requiere fijación quirúrgica',
            'stability': 'inestable',
            'is_major': True
        }
    elif 'galeazzi' in frac_lower:
        return {
            'classification': 'Fractura de Galeazzi',
            'affected_bone': 'Radio + Cúbito',
            'mechanism': 'Fractura radio + luxación cubital',
            'deformity': 'Desplazamiento del cúbito distal',
            'management': '⚠️ QUIRÚRGICO - RAFI obligatoria',
            'stability': 'inestable',
            'is_major': True
        }
    elif 'barton' in frac_lower:
        return {
            'classification': 'Fractura de Barton',
            'affected_bone': 'Radio',
            'mechanism': 'Fractura-luxación intrarticular',
            'deformity': 'Subluxación carpiana',
            'management': '⚠️ QUIRÚRGICO - Placa volar',
            'stability': 'inestable',
            'is_major': True
        }
    elif 'tillaux' in frac_lower:
        return {
            'classification': 'Fractura de Tillaux',
            'affected_bone': 'Tibia',
            'mechanism': 'Avulsión epífisis tibial (adolescente)',
            'deformity': 'Fractura vertical epífisis',
            'management': 'Si >2mm desplazamiento → cirugía',
            'stability': 'variable',
            'is_major': True
        }
    else:
        return {
            'classification': 'Línea de fractura',
            'affected_bone': fracture_name,
            'mechanism': 'Indeterminado',
            'management': 'Evaluación clínica completa',
            'stability': 'indeterminado',
            'is_major': True
        }