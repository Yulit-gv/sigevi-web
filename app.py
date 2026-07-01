# app.py
import streamlit as st
import os
import tempfile
from datetime import datetime
from dotenv import load_dotenv

# ============================================
# 1. CONFIGURACIÓN DE LA PÁGINA (SIEMPRE PRIMERO)
# ============================================

st.set_page_config(
    page_title="SiGeVI - Sistema de Gestión Integral",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# 2. CARGAR VARIABLES DE ENTORNO
# ============================================

load_dotenv()

# ============================================
# 3. CONFIGURACIÓN DE RUTAS
# ============================================

# Detectar Streamlit Cloud
IN_STREAMLIT_CLOUD = os.path.exists('/mount/src/')

if IN_STREAMLIT_CLOUD:
    RUTA_EXCEL_FIJA = os.path.join(tempfile.gettempdir(), 'sigevi_data')
    RUTA_ESTRUCTURA_FIJA = os.path.join(tempfile.gettempdir(), 'sigevi_estructuras')
else:
    RUTA_EXCEL_FIJA = "data"
    RUTA_ESTRUCTURA_FIJA = r"C:\Users\grupo\OneDrive - Grupo Constructor\Grupo Constructor - SiGeVi_Control"

# Crear carpetas si no existen
try:
    os.makedirs(RUTA_EXCEL_FIJA, exist_ok=True)
    os.makedirs(RUTA_ESTRUCTURA_FIJA, exist_ok=True)
except:
    pass

# ============================================
# 4. INICIALIZAR SESIÓN
# ============================================

if 'username' not in st.session_state:
    st.session_state.username = "Usuario"

if 'ruta_excel' not in st.session_state:
    st.session_state.ruta_excel = RUTA_EXCEL_FIJA

if 'ruta_estructura' not in st.session_state:
    st.session_state.ruta_estructura = RUTA_ESTRUCTURA_FIJA

# ============================================
# 5. SIDEBAR - Navegación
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
    
    # Mostrar entorno
    if IN_STREAMLIT_CLOUD:
        st.caption("🌐 Entorno: **Streamlit Cloud**")
    else:
        st.caption("🖥️ Entorno: **Local**")

# ============================================
# 6. CONTENIDO PRINCIPAL - HEADER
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
# 7. IMPORTAR PÁGINAS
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
# 8. FOOTER
# ============================================

st.markdown("""
    <div style="text-align: center; padding: 1.5rem; color: #666; 
                font-size: 0.9rem; border-top: 1px solid #e8eaf6; margin-top: 2rem;">
        <p>🏗️ SiGeVI - Sistema de Gestión y Visibilidad Integral</p>
        <p style="font-size: 0.8rem; color: #999;">MVP - Generación de Estructura de Carpetas</p>
    </div>
""", unsafe_allow_html=True)