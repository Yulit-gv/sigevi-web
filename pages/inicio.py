# pages/inicio.py
import streamlit as st
import os
import pandas as pd
from utils.excel_service import ExcelService

def show():
    st.markdown("### 📊 Dashboard Principal")
    
    # Usar ruta configurada
    ruta_excel = st.session_state.get('ruta_excel', 'data')
    excel = ExcelService(ruta_base=ruta_excel)
    
    # Obtener datos
    df_empresas = excel.get_empresas()
    df_proyectos = excel.get_proyectos()
    df_bitacora = excel.get_bitacora(limit=10)
    
    # Métricas
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
            <div style="background: #f5f7fa; padding: 1.5rem; border-radius: 12px; text-align: center; border-left: 4px solid #1a237e;">
                <div style="font-size: 2.5rem; font-weight: 700; color: #1a237e;">{len(df_empresas)}</div>
                <div>🏢 Empresas</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div style="background: #f5f7fa; padding: 1.5rem; border-radius: 12px; text-align: center; border-left: 4px solid #1a237e;">
                <div style="font-size: 2.5rem; font-weight: 700; color: #1a237e;">{len(df_proyectos)}</div>
                <div>📁 Proyectos</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
            <div style="background: #f5f7fa; padding: 1.5rem; border-radius: 12px; text-align: center; border-left: 4px solid #1a237e;">
                <div style="font-size: 2.5rem; font-weight: 700; color: #1a237e;">{len(df_bitacora)}</div>
                <div>📝 Acciones</div>
            </div>
        """, unsafe_allow_html=True)
    
    # ===== BOTÓN PARA GENERAR REPORTE =====
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📊 Generar Reporte General", use_container_width=True):
            with st.spinner("Generando reporte..."):
                exito, mensaje, ruta = excel.generar_reporte_general()
                if exito:
                    st.success(mensaje)
                    st.info(f"📁 Ubicación: `{ruta}`")
                    
                    # Botón para descargar el reporte
                    if os.path.exists(ruta):
                        with open(ruta, "rb") as f:
                            st.download_button(
                                label="📥 Descargar Reporte",
                                data=f.read(),
                                file_name=os.path.basename(ruta),
                                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                use_container_width=True
                            )
                else:
                    st.error(mensaje)
    
    # ===== Últimas acciones =====
    st.markdown("---")
    st.markdown("### 📋 Últimas Acciones")
    
    if df_bitacora.empty:
        st.info("ℹ️ No hay acciones registradas aún")
    else:
        for _, row in df_bitacora.iterrows():
            st.info(f"🕐 {row.get('Fecha', '')} - **{row.get('Modulo', '')}**: {row.get('Accion', '')} {row.get('Detalles', '')}")