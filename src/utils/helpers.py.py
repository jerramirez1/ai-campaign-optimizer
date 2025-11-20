import pandas as pd
import os

def load_sample_data(data_type):
    """Cargar datos de ejemplo desde la carpeta data/samples"""
    base_path = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'samples')
    
    file_map = {
        'instagram': 'sample_instagram_data.csv',
        'facebook': 'sample_facebook_posts.csv',
        'interactions': 'sample_user_interactions.csv'
    }
    
    if data_type not in file_map:
        raise ValueError(f"Tipo de datos no válido: {data_type}")
    
    file_path = os.path.join(base_path, file_map[data_type])
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Archivo no encontrado: {file_path}")
    
    return pd.read_csv(file_path)

def format_metrics(value, metric_type='number'):
    """Formatear métricas para display"""
    if metric_type == 'percentage':
        return f"{value:.1f}%"
    elif metric_type == 'currency':
        return f"${value:,.0f}"
    elif metric_type == 'large_number':
        if value >= 1000000:
            return f"{value/1000000:.1f}M"
        elif value >= 1000:
            return f"{value/1000:.1f}K"
        else:
            return f"{value:,}"
    else:
        return f"{value:,}"

def calculate_engagement_rate(likes, comments, shares, followers):
    """Calcular tasa de engagement"""
    if followers == 0:
        return 0
    total_engagement = likes + comments + (shares * 2)  # Shares valen doble
    return (total_engagement / followers) * 100