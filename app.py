# app.py
import streamlit as st
import os
from datetime import datetime
from dotenv import load_dotenv

# ============================================
# CARGAR VARIABLES DE ENTORNO
# ============================================

# Cargar .env.production si existe (producción), sino .env (local)
if os.path.exists('.env.production'):
    load_dotenv('.env.production')
else:
    load_dotenv()

# ============================================
# CONFIGURACIÓN DE RUTAS
# ============================================

# En producción: usar variables de entorno
# En local: usar rutas fijas

# Obtener rutas desde variables de entorno o usar las fijas
RUTA_ESTRUCTURA = os.getenv('RUTA_ESTRUCTURA')
RUTA_EXCEL = os.getenv('RUTA_EXCEL')

# Si no hay variables de entorno (entorno local), usar rutas fijas
if not RUTA_ESTRUCTURA:
    RUTA_ESTRUCTURA = r"C:\Users\grupo\OneDrive - Grupo Constructor\Grupo Constructor - SiGeVi_Control"

if not RUTA_EXCEL:
    RUTA_EXCEL = "data"

# Configuración de la página
st.set_page_config(
    page_title="SiGeVI - Sistema de Gestión Integral",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# INICIALIZAR SESIÓN
# ============================================

if 'username' not in st.session_state:
    st.session_state.username = "Usuario"

# Usar las rutas configuradas
st.session_state.ruta_excel = RUTA_EXCEL
st.session_state.ruta_estructura = RUTA_ESTRUCTURA

# ============================================
# SIDEBAR - Navegación
# ============================================

with st.sidebar:
    st.markdown("""
        <div style="text-align: center; padding: 1rem 0;">
            <h2 style="color: #1a237e; margin: 0;">🏗️ SiGeVI</h2>
            <p style="color: #666; margin: 0; font-size: 0.9rem;">Sistema de Gestión Integral</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    menu = st.radio(
        "📋 NAVEGACIÓN",
        [
            "🏠 Inicio",
            "🏢 Empresas",
            "📁 Proyectos",
            "📂 Estructura",
            "⚙️ Configuración"
        ],
        index=0
    )
    
    st.markdown("---")
    st.caption(f"📅 {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    st.caption("v1.0 MVP")
    st.caption(f"👤 Usuario: {st.session_state.username}")
    
    with st.expander("📁 Rutas actuales"):
        st.caption(f"📄 Excel: `{st.session_state.ruta_excel}`")
        st.caption(f"📁 Estructura: `{st.session_state.ruta_estructura}`")
    
    # Mostrar entorno (local/producción)
    if os.getenv('RUTA_ESTRUCTURA'):
        st.caption("🌐 Entorno: **Producción**")
    else:
        st.caption("🖥️ Entorno: **Local**")

# ============================================
# CONTENIDO PRINCIPAL - HEADER
# ============================================

st.markdown("""
    <div style="background: linear-gradient(135deg, #1a237e, #0d47a1); 
                padding: 1.5rem; border-radius: 12px; color: white; 
                text-align: center; margin-bottom: 2rem;">
        <h1 style="margin: 0;">🏗️ SiGeVI</h1>
        <p style="margin: 0.5rem 0 0 0; opacity: 0.9;">Sistema de Gestión y Visibilidad Integral</p>
    </div>
""", unsafe_allow_html=True)

# ============================================
# IMPORTAR PÁGINAS
# ============================================

if menu == "🏠 Inicio":
    import pages.inicio as inicio
    inicio.show()
elif menu == "🏢 Empresas":
    import pages.empresas as empresas
    empresas.show()
elif menu == "📁 Proyectos":
    import pages.proyectos as proyectos
    proyectos.show()
elif menu == "📂 Estructura":
    import pages.estructura as estructura
    estructura.show()
elif menu == "⚙️ Configuración":
    import pages.configuracion as configuracion
    configuracion.show()

# ============================================
# FOOTER
# ============================================

st.markdown("""
    <div style="text-align: center; padding: 1.5rem; color: #666; 
                font-size: 0.9rem; border-top: 1px solid #e8eaf6; margin-top: 2rem;">
        <p>🏗️ SiGeVI - Sistema de Gestión y Visibilidad Integral</p>
        <p style="font-size: 0.8rem; color: #999;">MVP - Generación de Estructura de Carpetas</p>
    </div>
""", unsafe_allow_html=True)