# pages/configuracion.py
import streamlit as st
import os
from datetime import datetime
from utils.excel_service import ExcelService
from utils.estructura_service import EstructuraService

def show():
    st.markdown("### ⚙️ Configuración del Sistema")
    
    # Inicializar servicios con rutas actuales
    ruta_excel_actual = st.session_state.get('ruta_excel', 'data')
    ruta_estructura_actual = st.session_state.get('ruta_estructura', './estructuras_generadas')
    
    excel = ExcelService(ruta_base=ruta_excel_actual)
    estructura = EstructuraService(ruta_base=ruta_estructura_actual)
    
    # ===== CONFIGURACIÓN DE RUTAS =====
    st.subheader("📁 Configuración de Rutas")
    
    st.info("💡 Define las rutas donde se guardarán los archivos y estructuras")
    
    col1, col2 = st.columns(2)
    
    with col1:
        nueva_ruta_excel = st.text_input(
            "📁 Ruta para archivos Excel",
            value=ruta_excel_actual,
            help="Ruta donde se guardarán los archivos Excel (empresas, proyectos, bitácora, reportes)"
        )
        
        # Verificar si la ruta existe
        if os.path.exists(nueva_ruta_excel):
            st.success(f"✅ La ruta existe")
        else:
            st.warning(f"⚠️ La ruta no existe, se creará automáticamente")
    
    with col2:
        nueva_ruta_estructura = st.text_input(
            "📁 Ruta para estructuras de carpetas",
            value=ruta_estructura_actual,
            help="Ruta donde se crearán las carpetas de los proyectos"
        )
        
        if os.path.exists(nueva_ruta_estructura):
            st.success(f"✅ La ruta existe")
        else:
            st.warning(f"⚠️ La ruta no existe, se creará automáticamente")
    
    # Botón para guardar configuración
    if st.button("💾 Guardar Configuración de Rutas", use_container_width=True):
        try:
            # Crear carpetas si no existen
            os.makedirs(nueva_ruta_excel, exist_ok=True)
            os.makedirs(nueva_ruta_estructura, exist_ok=True)
            
            # Guardar en sesión
            st.session_state.ruta_excel = nueva_ruta_excel
            st.session_state.ruta_estructura = nueva_ruta_estructura
            
            st.success("✅ Rutas actualizadas correctamente")
            st.info(f"📁 Excel: `{nueva_ruta_excel}`")
            st.info(f"📁 Estructura: `{nueva_ruta_estructura}`")
            
            # Registrar en bitácora
            excel.registrar_bitacora(
                accion="Configuración de rutas actualizada",
                modulo="Configuración",
                usuario=st.session_state.get('username', 'Usuario'),
                detalles=f"Excel: {nueva_ruta_excel}, Estructura: {nueva_ruta_estructura}"
            )
            
        except Exception as e:
            st.error(f"❌ Error al guardar configuración: {str(e)}")
    
    # ===== INFORMACIÓN DEL SISTEMA =====
    st.markdown("---")
    st.subheader("📋 Información del Sistema")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Versión:** v1.0 MVP")
        st.markdown("**Arquitectura:** Streamlit + Excel")
        st.markdown(f"**Fecha:** {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    
    with col2:
        st.markdown("**Estado:** 🟢 Activo")
        st.markdown(f"**Archivos Excel:** {len(os.listdir(ruta_excel_actual)) if os.path.exists(ruta_excel_actual) else 0}")
        st.markdown(f"**Estructuras:** {len(os.listdir(ruta_estructura_actual)) if os.path.exists(ruta_estructura_actual) else 0}")
    
    # ===== LISTA DE ARCHIVOS =====
    st.markdown("---")
    st.subheader("📄 Archivos de Datos")
    
    if os.path.exists(ruta_excel_actual):
        files = [f for f in os.listdir(ruta_excel_actual) if f.endswith('.xlsx')]
        if files:
            for file in sorted(files, key=lambda x: os.path.getmtime(os.path.join(ruta_excel_actual, x)), reverse=True):
                file_path = os.path.join(ruta_excel_actual, file)
                size = os.path.getsize(file_path)
                modified = datetime.fromtimestamp(os.path.getmtime(file_path)).strftime('%d/%m/%Y %H:%M')
                st.caption(f"📄 {file} ({size} bytes) - Modificado: {modified}")
        else:
            st.info("ℹ️ No hay archivos Excel en la carpeta")
    else:
        st.warning(f"⚠️ La carpeta `{ruta_excel_actual}` no existe")