import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import sys
import os
from pathlib import Path

# Agregar el path para importar módulos internos
current_dir = Path(__file__).parent
src_path = current_dir.parent
sys.path.append(str(src_path))

from models.ml_models import SocialMediaAnalyzer
from utils.helpers import load_sample_data, format_metrics
from app.routes.auth import mock_authentication
from app.routes.analysis import analyze_social_media_data, generate_content_insights

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# Configuración de la página
st.set_page_config(
    page_title="AI Campaign Optimizer",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado

def load_css():
    css_path = current_dir / "static" / "css" / "custom.css"
    if css_path.exists():
        with open(css_path) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
            
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
    }
    .success-text {
        color: #28a745;
        font-weight: bold;
    }
    .warning-text {
        color: #ffc107;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

class CampaignOptimizerApp:
    def __init__(self):
        self.analyzer = SocialMediaAnalyzer()
        self.data_loaded = False
        
    def load_data(self):
        """Cargar datos de ejemplo"""
        try:
            self.instagram_data = load_sample_data('instagram')
            self.facebook_data = load_sample_data('facebook')
            self.interactions_data = load_sample_data('interactions')
            self.data_loaded = True
            return True
        except Exception as e:
            st.error(f"Error cargando datos: {e}")
            return False
    
    def render_sidebar(self):
        """Renderizar la barra lateral"""
        st.sidebar.title("🔧 Configuración")
        
        st.sidebar.markdown("### Plataformas")
        platform = st.sidebar.selectbox(
            "Selecciona la plataforma:",
            ["Instagram", "Facebook", "Todas"]
        )
        
        st.sidebar.markdown("### Análisis")
        analysis_type = st.sidebar.selectbox(
            "Tipo de análisis:",
            ["Análisis General", "Análisis de Audiencia", "Recomendaciones de Contenido"]
        )
        
        st.sidebar.markdown("---")
        st.sidebar.markdown("### Información del Proyecto")
        st.sidebar.info("""
        **AI Campaign Optimizer**  
        Versión 1.0  
        Proyecto Académico  
        Corporación Universitaria Iberoamericana
        """)
        
        return platform, analysis_type
    
    def render_dashboard(self):
        """Renderizar el dashboard principal"""
        st.markdown('<div class="main-header">🚀 AI Campaign Optimizer</div>', unsafe_allow_html=True)
        
        # Métricas principales
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_accounts = len(self.instagram_data)
            st.metric("Cuentas Analizadas", total_accounts)
        
        with col2:
            avg_engagement = self.instagram_data['engagement_rate'].mean()
            st.metric("Engagement Promedio", f"{avg_engagement:.1f}%")
        
        with col3:
            total_followers = self.instagram_data['followers'].sum()
            st.metric("Total Seguidores", f"{total_followers:,}")
        
        with col4:
            avg_posts = self.instagram_data['posts_count'].mean()
            st.metric("Posts Promedio", f"{avg_posts:.0f}")
    
    def render_audience_analysis(self):
        """Renderizar análisis de audiencia"""
        st.header("📊 Análisis de Audiencia")
        
        # Demografía por género
        col1, col2 = st.columns(2)
        
        with col1:
            gender_dist = self.instagram_data['gender'].value_counts()
            fig_gender = px.pie(
                values=gender_dist.values,
                names=gender_dist.index,
                title="Distribución por Género"
            )
            st.plotly_chart(fig_gender, use_container_width=True)
        
        with col2:
            age_dist = self.instagram_data['age_range'].value_counts()
            fig_age = px.bar(
                x=age_dist.index,
                y=age_dist.values,
                title="Distribución por Rango de Edad",
                labels={'x': 'Rango de Edad', 'y': 'Cantidad'}
            )
            st.plotly_chart(fig_age, use_container_width=True)
        
        # Mapa de ubicaciones
        st.subheader("📍 Distribución Geográfica")
        location_dist = self.instagram_data['inferred_location'].value_counts()
        fig_map = px.bar(
            x=location_dist.index,
            y=location_dist.values,
            title="Distribución por Ubicación",
            labels={'x': 'Ciudad', 'y': 'Cuentas'}
        )
        st.plotly_chart(fig_map, use_container_width=True)
    
    def render_content_recommendations(self):
        """Renderizar recomendaciones de contenido"""
        st.header("💡 Recomendaciones de Contenido")
        
        # Análisis de intereses
        interests_analysis = self.analyzer.analyze_interests(self.instagram_data)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Intereses Principales")
            for interest, count in interests_analysis['top_interests'][:5]:
                st.write(f"🔹 **{interest}**: {count} menciones")
        
        with col2:
            st.subheader("Horarios Recomendados")
            best_times = self.analyzer.analyze_best_times(self.facebook_data)
            for time_slot, score in best_times[:3]:
                st.write(f"🕒 **{time_slot}**: Efectividad {score}%")
        
        # Recomendaciones específicas
        st.subheader("🎯 Recomendaciones Específicas")
        
        recommendations = self.analyzer.generate_recommendations(
            self.instagram_data, 
            self.facebook_data
        )
        
        for i, rec in enumerate(recommendations[:3], 1):
            with st.expander(f"Recomendación #{i}: {rec['type']}"):
                st.write(f"**Categoría:** {rec['category']}")
                st.write(f"**Descripción:** {rec['description']}")
                st.write(f"**Efectividad esperada:** {rec['effectiveness']}%")
    
    def render_engagement_analysis(self):
        """Renderizar análisis de engagement"""
        st.header("📈 Análisis de Engagement")
        
        # Top cuentas por engagement
        top_engagement = self.instagram_data.nlargest(5, 'engagement_rate')
        
        fig_engagement = px.bar(
            top_engagement,
            x='username',
            y='engagement_rate',
            title="Top 5 Cuentas por Engagement Rate",
            labels={'engagement_rate': 'Engagement Rate (%)', 'username': 'Cuenta'}
        )
        st.plotly_chart(fig_engagement, use_container_width=True)
        
        # Correlación followers vs engagement
        fig_scatter = px.scatter(
            self.instagram_data,
            x='followers',
            y='engagement_rate',
            size='posts_count',
            color='category',
            title="Relación: Seguidores vs Engagement Rate",
            labels={'followers': 'Seguidores', 'engagement_rate': 'Engagement Rate (%)'}
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
    
    def run(self):
        """Ejecutar la aplicación"""
        # Cargar datos
        if not self.data_loaded:
            with st.spinner("Cargando datos de ejemplo..."):
                if not self.load_data():
                    return
        
        # Sidebar
        platform, analysis_type = self.render_sidebar()
        
        # Navegación principal
        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 Dashboard", 
            "👥 Audiencia", 
            "💡 Recomendaciones", 
            "📈 Engagement"
        ])
        
        with tab1:
            self.render_dashboard()
            st.info("💡 Este dashboard muestra métricas generales de las cuentas analizadas.")
        
        with tab2:
            self.render_audience_analysis()
        
        with tab3:
            self.render_content_recommendations()
        
        with tab4:
            self.render_engagement_analysis()
        
        # Footer
        st.markdown("---")
        st.markdown(
            "**AI Campaign Optimizer** | Proyecto Académico | "
            "Corporación Universitaria Iberoamericana | "
            "Ingeniería de Software"
        )

# Ejecutar la aplicación
if __name__ == "__main__":
    app = CampaignOptimizerApp()
    app.run()