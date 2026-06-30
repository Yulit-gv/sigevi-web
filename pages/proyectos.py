# pages/proyectos.py
import streamlit as st
import pandas as pd
from datetime import date
from utils.excel_service import ExcelService

def show():
    st.markdown("### 📁 Gestión de Proyectos")
    
    excel = ExcelService()
    
    # Verificar que hay empresas registradas
    df_empresas = excel.get_empresas()
    if df_empresas.empty:
        st.warning("⚠️ Primero debes registrar una empresa antes de crear proyectos.")
        return
    
    tab1, tab2 = st.tabs(["📋 Lista de Proyectos", "➕ Nuevo Proyecto"])
    
    # ===== TAB 1: Lista de Proyectos =====
    with tab1:
        df = excel.get_proyectos()
        
        if df.empty:
            st.info("ℹ️ No hay proyectos registrados")
        else:
            # Crear diccionario de empresas
            empresas_dict = {}
            for _, row in df_empresas.iterrows():
                try:
                    empresas_dict[int(row['ID'])] = row['Nombre']
                except:
                    pass
            
            # Agregar columna de empresa
            df_proyectos = df.copy()
            df_proyectos['Empresa'] = df_proyectos['Empresa_ID'].astype(str).map(
                lambda x: empresas_dict.get(int(x), 'No encontrada') if x.isdigit() else 'No encontrada'
            )
            
            # Mostrar
            display_df = df_proyectos[['ID', 'Nombre', 'Empresa', 'Descripcion', 'Fecha_Inicio', 'Fecha_Fin']]
            display_df.columns = ['ID', 'Nombre', 'Empresa', 'Descripción', 'Inicio', 'Fin']
            
            st.dataframe(display_df, use_container_width=True, hide_index=True)
            
            # Detalle de cada proyecto
            for _, row in df_proyectos.iterrows():
                with st.expander(f"📁 {row['Nombre']}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Empresa:** {row.get('Empresa', 'No encontrada')}")
                        st.write(f"**Descripción:** {row.get('Descripcion', 'Sin descripción')}")
                    with col2:
                        st.write(f"**Inicio:** {row.get('Fecha_Inicio', 'No definida')}")
                        st.write(f"**Fin:** {row.get('Fecha_Fin', 'No definida')}")
                        if row.get('Carpeta_Ruta'):
                            st.write(f"**Carpeta:** {row.get('Carpeta_Ruta')}")
    
    # ===== TAB 2: Nuevo Proyecto =====
    with tab2:
        st.markdown("#### 📝 Datos del Proyecto")
        
        # Selección de empresa (fuera del formulario)
        empresas_list = df_empresas[['ID', 'Nombre']].to_dict('records')
        empresa_options = {str(row['ID']): row['Nombre'] for row in empresas_list}
        
        empresa_seleccionada = st.selectbox(
            "🏢 Empresa *",
            options=list(empresa_options.keys()),
            format_func=lambda x: empresa_options[x],
            key="empresa_proyecto"
        )
        
        with st.form("form_proyecto", clear_on_submit=True):
            # --- NOMBRE ---
            nombre = st.text_input(
                "📛 Nombre del proyecto *",
                placeholder="Ej: Edificio Torre Sur",
                help="Nombre que identifique el proyecto"
            )
            
            # --- DESCRIPCIÓN ---
            descripcion = st.text_area(
                "📝 Descripción *",
                placeholder="Descripción detallada del proyecto",
                height=80
            )
            
            # --- FECHAS (CON VALIDACIÓN EN TIEMPO REAL) ---
            col1, col2 = st.columns(2)
            with col1:
                fecha_inicio = st.date_input("📅 Fecha inicio *", value=date.today())
            with col2:
                fecha_fin = st.date_input("📅 Fecha fin *")
            
            # VALIDACIÓN EN TIEMPO REAL DE FECHAS
            if fecha_fin < fecha_inicio:
                st.error("❌ La fecha de fin no puede ser anterior a la fecha de inicio")
            elif fecha_fin == fecha_inicio:
                st.warning("⚠️ La fecha de fin es igual a la fecha de inicio")
            else:
                st.success("✅ Fechas válidas")
            
            st.markdown("*Los campos con * son obligatorios*")
            
            # --- BOTÓN DE REGISTRO ---
            submitted = st.form_submit_button("💾 Registrar Proyecto", use_container_width=True)
            
            if submitted:
                errors = []
                
                if not nombre:
                    errors.append("El nombre del proyecto es obligatorio")
                if not descripcion:
                    errors.append("La descripción es obligatoria")
                if fecha_fin < fecha_inicio:
                    errors.append("La fecha de fin no puede ser anterior a la fecha de inicio")
                
                if errors:
                    for error in errors:
                        st.error(f"❌ {error}")
                else:
                    empresa_id = int(empresa_seleccionada)
                    if excel.proyecto_existe(nombre, empresa_id):
                        st.error(f"❌ El proyecto '{nombre}' ya existe para esta empresa")
                    else:
                        proyecto_data = {
                            'nombre': nombre,
                            'empresa_id': empresa_id,
                            'descripcion': descripcion,
                            'fecha_inicio': fecha_inicio.strftime('%Y-%m-%d'),
                            'fecha_fin': fecha_fin.strftime('%Y-%m-%d'),
                            'carpeta_ruta': ''
                        }
                        
                        try:
                            new_id = excel.save_proyecto(proyecto_data)
                            
                            excel.registrar_bitacora(
                                accion="Proyecto registrado",
                                modulo="Proyectos",
                                usuario=st.session_state.get('username', 'Usuario'),
                                detalles=f"Proyecto: {nombre}, Empresa: {empresa_options[empresa_seleccionada]}"
                            )
                            
                            st.success(f"✅ ¡Proyecto '{nombre}' registrado exitosamente!")
                            st.balloons()
                            st.rerun()
                            
                        except Exception as e:
                            st.error(f"❌ Error al guardar: {str(e)}")