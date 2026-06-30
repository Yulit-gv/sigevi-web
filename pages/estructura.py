# pages/estructura.py
import streamlit as st
from utils.excel_service import ExcelService
from utils.estructura_service import EstructuraService

def show():
    st.markdown("### 📂 Generación de Estructura de Carpetas")
    
    # Obtener ruta configurada
    ruta_base = st.session_state.get('ruta_estructura', './estructuras_generadas')
    
    # Inicializar servicios
    excel = ExcelService(ruta_base=st.session_state.get('ruta_excel', 'data'))
    estructura_service = EstructuraService(ruta_base=ruta_base)
    
    # Obtener proyectos registrados
    df_proyectos = excel.get_proyectos()
    df_empresas = excel.get_empresas()
    
    if df_proyectos.empty:
        st.warning("⚠️ No hay proyectos registrados. Primero debes registrar un proyecto.")
        return
    
    # Crear diccionario de empresas
    empresas_dict = {}
    for _, row in df_empresas.iterrows():
        try:
            empresas_dict[int(row['ID'])] = row['Nombre']
        except:
            pass
    
    # Mostrar proyectos
    st.subheader("📋 Proyectos Registrados")
    
    df_proyectos['Empresa'] = df_proyectos['Empresa_ID'].astype(str).map(
        lambda x: empresas_dict.get(int(x), 'No encontrada') if x.isdigit() else 'No encontrada'
    )
    
    display_df = df_proyectos[['ID', 'Nombre', 'Empresa', 'Fecha_Registro']]
    display_df.columns = ['ID', 'Proyecto', 'Empresa', 'Registro']
    st.dataframe(display_df, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    # Selección de proyecto
    st.subheader("🚀 Generar Estructura")
    
    proyecto_options = {}
    for _, row in df_proyectos.iterrows():
        try:
            empresa_nombre = empresas_dict.get(int(row['Empresa_ID']), 'Sin empresa')
            proyecto_options[row['ID']] = f"{row['Nombre']} ({empresa_nombre})"
        except:
            proyecto_options[row['ID']] = row['Nombre']
    
    proyecto_seleccionado = st.selectbox(
        "Selecciona un proyecto:",
        options=list(proyecto_options.keys()),
        format_func=lambda x: proyecto_options[x]
    )
    
    proyecto_data = None
    empresa_nombre = ""
    for _, row in df_proyectos.iterrows():
        if row['ID'] == proyecto_seleccionado:
            proyecto_data = row
            try:
                empresa_nombre = empresas_dict.get(int(row['Empresa_ID']), 'Sin empresa')
            except:
                empresa_nombre = 'Sin empresa'
            break
    
    if proyecto_data is None:
        st.error("❌ No se encontró el proyecto seleccionado")
        return
    
    # Mostrar ruta actual
    st.caption(f"📁 Ruta actual: `{ruta_base}`")
    
    # Opciones de generación
    col1, col2 = st.columns(2)
    
    with col1:
        # Mostrar ruta base (solo lectura, configurable desde Configuración)
        st.text_input(
            "📁 Ruta base",
            value=ruta_base,
            disabled=True,
            help="Cambia la ruta desde Configuración"
        )
    
    with col2:
        st.write("")
        st.write("")
        generar_zip_checkbox = st.checkbox("📦 Generar también archivo ZIP para descargar", value=True)
    
    # Botón para generar estructura (CORREGIDO)
    if st.button("📂 Generar Estructura", use_container_width=True, type="primary"):
        with st.spinner("Generando estructura..."):
            # ===== LLAMADA CORREGIDA =====
            # Ahora solo pasamos empresa y proyecto (la ruta ya está en el servicio)
            exito, mensaje, ruta_generada = estructura_service.generar_local(
                empresa_nombre,
                proyecto_data['Nombre']
            )
            # ===========================
            
            if exito:
                st.success(mensaje)
                
                excel.registrar_bitacora(
                    accion="Estructura generada",
                    modulo="Estructura",
                    usuario=st.session_state.get('username', 'Usuario'),
                    detalles=f"Proyecto: {proyecto_data['Nombre']}, Ruta: {ruta_generada}"
                )
                
                st.info(f"📁 Carpeta generada en: `{ruta_generada}`")
                
                if generar_zip_checkbox:
                    zip_data, nombre_zip = estructura_service.generar_zip(
                        proyecto_data['Nombre'],
                        empresa_nombre
                    )
                    
                    st.download_button(
                        label="📥 Descargar ZIP",
                        data=zip_data,
                        file_name=nombre_zip,
                        mime="application/zip",
                        use_container_width=True
                    )
                
                st.balloons()
                
            else:
                st.error(mensaje)
    
    # Sección de regeneración
    st.markdown("---")
    st.subheader("🔄 Regenerar Estructura")
    
    st.caption("Si alguna carpeta se ha eliminado, puedes regenerarla.")
    
    ruta_existente = st.text_input(
        "📁 Ruta del proyecto existente",
        placeholder="Ej: ./estructuras_generadas/Empresa/Proyecto",
        help="Ingresa la ruta completa de la carpeta del proyecto que quieres regenerar"
    )
    
    if st.button("🔄 Regenerar Carpetas Faltantes", use_container_width=True):
        if not ruta_existente:
            st.error("❌ Ingresa una ruta válida")
        else:
            with st.spinner("Regenerando estructura..."):
                exito, mensaje, carpetas_creadas = estructura_service.regenerar(ruta_existente)
                
                if exito:
                    st.success(mensaje)
                    if carpetas_creadas > 0:
                        st.info(f"📁 Se crearon {carpetas_creadas} carpetas faltantes")
                    
                    excel.registrar_bitacora(
                        accion="Estructura regenerada",
                        modulo="Estructura",
                        usuario=st.session_state.get('username', 'Usuario'),
                        detalles=f"Ruta: {ruta_existente}, Carpetas creadas: {carpetas_creadas}"
                    )
                else:
                    st.error(mensaje)