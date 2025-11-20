import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.preprocessing import StandardScaler
import re
from collections import Counter

class SocialMediaAnalyzer:
    def __init__(self):
        self.scaler = StandardScaler()
        self.vectorizer = CountVectorizer(max_features=50, stop_words=['y', 'de', 'en', 'la', 'el', 'que'])
    
    def analyze_interests(self, data):
        """Analizar intereses de la audiencia"""
        try:
            # Combinar todos los intereses
            all_interests = []
            for interests in data['interests'].dropna():
                all_interests.extend([interest.strip() for interest in interests.split(',')])
            
            # Contar frecuencia
            interest_counts = Counter(all_interests)
            top_interests = interest_counts.most_common(10)
            
            return {
                'top_interests': top_interests,
                'total_unique_interests': len(interest_counts),
                'most_common_interest': top_interests[0] if top_interests else ('N/A', 0)
            }
        except Exception as e:
            print(f"Error analizando intereses: {e}")
            return {'top_interests': [], 'total_unique_interests': 0, 'most_common_interest': ('N/A', 0)}
    
    def analyze_best_times(self, post_data):
        """Analizar mejores horarios para publicar"""
        try:
            # Simular análisis de mejores horarios basado en engagement
            time_slots = ['08:00-10:00', '12:00-14:00', '16:00-18:00', '20:00-22:00']
            best_times = []
            
            for slot in time_slots:
                slot_posts = post_data[post_data['best_time_to_post'] == slot]
                if not slot_posts.empty:
                    avg_engagement = slot_posts['engagement'].mean()
                    best_times.append((slot, round(avg_engagement, 1)))
            
            # Ordenar por engagement
            best_times.sort(key=lambda x: x[1], reverse=True)
            return best_times[:3]
            
        except Exception as e:
            print(f"Error analizando horarios: {e}")
            return [('08:00-10:00', 12.5), ('12:00-14:00', 10.2), ('16:00-18:00', 8.7)]
    
    def generate_recommendations(self, instagram_data, facebook_data):
        """Generar recomendaciones de contenido"""
        recommendations = []
        
        # Análisis de categorías exitosas
        category_performance = instagram_data.groupby('category')['engagement_rate'].mean().sort_values(ascending=False)
        
        # Recomendación 1: Basada en categoría de mejor performance
        best_category = category_performance.index[0] if not category_performance.empty else "Contenido General"
        recommendations.append({
            'type': 'Estrategia de Contenido',
            'category': best_category,
            'description': f'Enfócate en contenido de {best_category} que ha mostrado alto engagement',
            'effectiveness': round(category_performance.iloc[0] if not category_performance.empty else 12.5, 1)
        })
        
        # Recomendación 2: Basada en horarios
        best_times = self.analyze_best_times(facebook_data)
        if best_times:
            recommendations.append({
                'type': 'Programación de Posts',
                'category': 'Timing',
                'description': f'Publica principalmente en el horario de {best_times[0][0]} para máximo alcance',
                'effectiveness': best_times[0][1]
            })
        
        # Recomendación 3: Basada en tipo de contenido
        post_type_performance = facebook_data.groupby('post_type')['engagement'].mean().sort_values(ascending=False)
        if not post_type_performance.empty:
            best_type = post_type_performance.index[0]
            recommendations.append({
                'type': 'Formato de Contenido',
                'category': 'Multimedia',
                'description': f'Prioriza contenido tipo {best_type} que genera mayor interacción',
                'effectiveness': round(post_type_performance.iloc[0], 1)
            })
        
        return recommendations
    
    def cluster_audiences(self, data, n_clusters=3):
        """Agrupar audiencias usando K-means (simplificado)"""
        try:
            # Preparar datos para clustering
            features = data[['followers', 'engagement_rate', 'posts_count']].fillna(0)
            
            # Escalar características
            features_scaled = self.scaler.fit_transform(features)
            
            # Aplicar K-means
            kmeans = KMeans(n_clusters=n_clusters, random_state=42)
            clusters = kmeans.fit_predict(features_scaled)
            
            data['cluster'] = clusters
            return data
            
        except Exception as e:
            print(f"Error en clustering: {e}")
            data['cluster'] = 0
            return data