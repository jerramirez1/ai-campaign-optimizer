#!/usr/bin/env python3
"""
Script para generar datos de ejemplo para AI Campaign Optimizer
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_sample_instagram_data():
    """Genera datos de ejemplo para cuentas de Instagram"""
    
    accounts = []
    for i in range(1, 21):
        account = {
            'user_id': i,
            'username': f'business_account_{i}',
            'full_name': f'Empresa Ejemplo {i}',
            'followers': random.randint(500, 10000),
            'following': random.randint(100, 1000),
            'posts_count': random.randint(20, 300),
            'biography': f'Descripción de la empresa ejemplo {i}',
            'is_business': True,
            'category': random.choice(['Restaurant', 'Cafe', 'Clothing Store', 'Technology', 'Health/Beauty']),
            'engagement_rate': round(random.uniform(2.0, 8.0), 1),
            'last_post_likes': random.randint(50, 500),
            'last_post_comments': random.randint(5, 50),
            'interests': random.choice(['comida,tecnologia,moda', 'cafe,musica,arte', 'deportes,salud,fitness']),
            'age_range': random.choice(['18-25', '25-35', '35-45', '45-55']),
            'gender': random.choice(['M', 'F']),
            'inferred_location': random.choice(['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena'])
        }
        accounts.append(account)
    
    df = pd.DataFrame(accounts)
    df.to_csv('data/samples/sample_instagram_data.csv', index=False)
    print("✅ Datos de Instagram generados exitosamente")

def generate_sample_facebook_posts():
    """Genera datos de ejemplo para posts de Facebook"""
    
    posts = []
    for i in range(1, 31):
        post = {
            'post_id': 100 + i,
            'account_id': random.randint(1, 10),
            'post_type': random.choice(['image', 'video', 'text', 'carousel']),
            'content': f'Contenido del post ejemplo {i}',
            'likes': random.randint(20, 600),
            'comments': random.randint(5, 100),
            'shares': random.randint(1, 50),
            'post_date': datetime.now() - timedelta(days=random.randint(1, 30)),
            'reach': random.randint(500, 5000),
            'engagement': round(random.uniform(5.0, 20.0), 1),
            'content_category': random.choice(['food', 'fashion', 'technology', 'travel', 'education']),
            'best_time_to_post': random.choice(['08:00-10:00', '12:00-14:00', '16:00-18:00', '20:00-22:00']),
            'target_gender': random.choice(['M', 'F', 'Both']),
            'target_age_range': random.choice(['18-25', '25-35', '35-45', '45-55'])
        }
        posts.append(post)
    
    df = pd.DataFrame(posts)
    df.to_csv('data/samples/sample_facebook_posts.csv', index=False)
    print("✅ Datos de Facebook generados exitosamente")

def generate_sample_interactions():
    """Genera datos de ejemplo para interacciones de usuarios"""
    
    interactions = []
    for i in range(1, 101):
        interaction = {
            'interaction_id': 1000 + i,
            'post_id': random.randint(101, 130),
            'user_id': random.randint(200, 300),
            'interaction_type': random.choice(['like', 'comment', 'share']),
            'interaction_time': datetime.now() - timedelta(hours=random.randint(1, 720)),
            'user_age': random.randint(18, 60),
            'user_gender': random.choice(['M', 'F']),
            'user_interests': random.choice(['tecnologia,deportes,musica', 'comida,viajes,moda', 'arte,cine,literatura']),
            'user_location': random.choice(['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena'])
        }
        interactions.append(interaction)
    
    df = pd.DataFrame(interactions)
    df.to_csv('data/samples/sample_user_interactions.csv', index=False)
    print("✅ Datos de interacciones generados exitosamente")

if __name__ == "__main__":
    print("🎯 Generando datos de ejemplo para AI Campaign Optimizer...")
    generate_sample_instagram_data()
    generate_sample_facebook_posts()
    generate_sample_interactions()
    print("🎉 Todos los datos de ejemplo han sido generados exitosamente!")