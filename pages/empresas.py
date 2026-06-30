# pages/empresas.py
import streamlit as st
import pandas as pd
from utils.excel_service import ExcelService
from utils.validators import ValidadorRFC

def show():
    st.markdown("### 🏢 Gestión de Empresas")
    
    excel = ExcelService()
    
    tab1, tab2 = st.tabs(["📋 Lista de Empresas", "➕ Nueva Empresa"])
    
    # ===== TAB 1: Lista de Empresas =====
    with tab1:
        df = excel.get_empresas()
        
        if df.empty:
            st.info("ℹ️ No hay empresas registradas")
        else:
            display_df = df[['ID', 'Nombre', 'Tipo_Persona', 'RFC', 'Regimen_Fiscal', 'Fecha_Registro']]
            display_df.columns = ['ID', 'Nombre', 'Tipo', 'RFC', 'Régimen', 'Registro']
            st.dataframe(display_df, use_container_width=True, hide_index=True)
            
            for _, row in df.iterrows():
                with st.expander(f"🏢 {row['Nombre']}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Tipo:** {row.get('Tipo_Persona', 'No registrado')}")
                        st.write(f"**RFC:** {row.get('RFC', 'No registrado')}")
                        st.write(f"**Régimen:** {row.get('Regimen_Fiscal', 'No registrado')}")
                    with col2:
                        st.write(f"**Representante:** {row.get('Representante_Legal', 'No registrado')}")
                        st.write(f"**Registro:** {row.get('Fecha_Registro', 'No registrado')}")
                    
                    # --- AGREGAR BOTÓN PARA GENERAR ARCHIVO ---
                    if st.button(f"📄 Generar archivo de empresa", key=f"gen_{row['ID']}"):
                        with st.spinner("Generando archivo..."):
                            exito, mensaje, ruta = excel.generar_archivo_empresa(int(row['ID']))
                            if exito:
                                st.success(mensaje)
                                st.info(f"📁 Ubicación: `{ruta}`")
                            else:
                                st.error(mensaje)

    # ===== TAB 2: Nueva Empresa =====
    with tab2:
        st.markdown("#### 📝 Datos de la Empresa")
        
        # Selector de tipo de persona (FUERA del formulario para actualización en tiempo real)
        tipo_persona = st.selectbox(
            "👤 Tipo de persona *",
            options=["", "Fisica", "Moral"],
            format_func=lambda x: "Selecciona..." if x == "" else f"Persona {x}",
            key="tipo_persona_select"
        )
        
        with st.form("form_empresa", clear_on_submit=True):
            # --- NOMBRE ---
            nombre = st.text_input(
                "📛 Nombre de la empresa *",
                placeholder="Ej: Constructora ABC S.A. de C.V."
            )
            
            # --- RFC (CON VALIDACIÓN EN TIEMPO REAL) ---
            rfc = ""
            rfc_valido = False
            rfc_mensaje = ""
            
            if tipo_persona == "Moral":
                rfc = st.text_input(
                    "🔢 RFC Persona Moral *",
                    placeholder="Ej: ABC123456789",
                    help="3 letras + 6 números + 3 alfanuméricos = 12 caracteres",
                    max_chars=12,
                    key="rfc_moral_input"
                )
                
                # VALIDACIÓN EN TIEMPO REAL PARA RFC MORAL
                if rfc:
                    valido, mensaje = ValidadorRFC.validar_rfc_persona_moral(rfc)
                    rfc_valido = valido
                    rfc_mensaje = mensaje
                    if valido:
                        st.success(f"✅ {mensaje}")
                    else:
                        st.error(f"❌ {mensaje}")
                
            elif tipo_persona == "Fisica":
                rfc = st.text_input(
                    "🔢 RFC Persona Física *",
                    placeholder="Ej: ABCD123456789",
                    help="4 letras + 6 números + 3 alfanuméricos = 13 caracteres",
                    max_chars=13,
                    key="rfc_fisica_input"
                )
                
                # VALIDACIÓN EN TIEMPO REAL PARA RFC FÍSICA
                if rfc:
                    valido, mensaje = ValidadorRFC.validar_rfc_persona_fisica(rfc)
                    rfc_valido = valido
                    rfc_mensaje = mensaje
                    if valido:
                        st.success(f"✅ {mensaje}")
                    else:
                        st.error(f"❌ {mensaje}")
            else:
                st.info("ℹ️ Selecciona un tipo de persona para ingresar el RFC")
            
            # --- RÉGIMEN FISCAL ---
            regimen_fiscal = st.selectbox(
                "📋 Régimen fiscal *",
                options=[
                    "",
                    "601 Régimen General de Ley Personas Morales",
                    "602 Régimen Simplificado de Ley Personas Morales",
                    "612 Régimen de las Personas Físicas con Actividades Empresariales y Profesionales",
                    "626 Régimen Simplificado de Confianza (RESICO)"
                ],
                format_func=lambda x: "Selecciona..." if x == "" else x
            )
            
            # --- DIRECCIÓN Y GIRO ---
            col1, col2 = st.columns(2)
            with col1:
                direccion = st.text_area(
                    "📍 Dirección *",
                    placeholder="Calle, número, colonia, ciudad, estado, CP",
                    height=80
                )
            
            with col2:
                giro_principal = st.text_area(
                    "🏭 Giro principal *",
                    placeholder="Ej: Construcción de viviendas, Edificación, etc.",
                    height=80
                )
            
            # --- REPRESENTANTE LEGAL ---
            representante_legal = st.text_input(
                "👤 Representante legal *",
                placeholder="Nombre completo del representante legal"
            )
            
            st.markdown("*Los campos con * son obligatorios*")
            
            # --- BOTÓN DE REGISTRO ---
            submitted = st.form_submit_button("💾 Registrar Empresa", use_container_width=True)
            
            # --- VALIDACIÓN AL ENVIAR ---
            if submitted:
                errors = []
                
                if not nombre:
                    errors.append("El nombre de la empresa es obligatorio")
                if not tipo_persona:
                    errors.append("El tipo de persona es obligatorio")
                if not rfc:
                    errors.append("El RFC es obligatorio")
                elif tipo_persona and not rfc_valido:
                    errors.append(rfc_mensaje or "El RFC no es válido")
                if not regimen_fiscal:
                    errors.append("El régimen fiscal es obligatorio")
                if not direccion:
                    errors.append("La dirección es obligatoria")
                if not giro_principal:
                    errors.append("El giro principal es obligatorio")
                if not representante_legal:
                    errors.append("El representante legal es obligatorio")
                
                if errors:
                    for error in errors:
                        st.error(f"❌ {error}")
                else:
                    if excel.empresa_existe(nombre):
                        st.error(f"❌ La empresa '{nombre}' ya está registrada")
                    else:
                        empresa_data = {
                            'nombre': nombre,
                            'tipo_persona': tipo_persona,
                            'rfc': rfc.upper().strip(),
                            'regimen_fiscal': regimen_fiscal,
                            'direccion': direccion,
                            'giro_principal': giro_principal,
                            'representante_legal': representante_legal
                        }
                        
                        try:
                            new_id = excel.save_empresa(empresa_data)
                            
                            excel.registrar_bitacora(
                                accion="Empresa registrada",
                                modulo="Empresas",
                                usuario=st.session_state.get('username', 'Usuario'),
                                detalles=f"Nombre: {nombre}, RFC: {rfc}"
                            )
                            
                            st.success(f"✅ ¡Empresa '{nombre}' registrada exitosamente!")
                            st.balloons()
                            st.rerun()
                            
                        except Exception as e:
                            st.error(f"❌ Error al guardar: {str(e)}")

                        # pages/empresas.py - Dentro del bloque de guardado

                        try:
                            new_id = excel.save_empresa(empresa_data)
                            
                            # --- CREAR CARPETA DE LA EMPRESA ---
                            from utils.estructura_service import EstructuraService
                            estructura_service = EstructuraService()
                            ruta_base = "./empresas"
                            exito, mensaje, ruta = estructura_service.crear_carpeta_empresa(ruta_base, nombre)
                            
                            if exito:
                                st.info(f"📁 {mensaje}")
                            else:
                                st.warning(f"⚠️ {mensaje}")
                            
                            excel.registrar_bitacora(
                                accion="Empresa registrada",
                                modulo="Empresas",
                                usuario=st.session_state.get('username', 'Usuario'),
                                detalles=f"Nombre: {nombre}, RFC: {rfc}, Carpeta: {ruta if exito else 'No creada'}"
                            )
                            
                            st.success(f"✅ ¡Empresa '{nombre}' registrada exitosamente!")
                            st.balloons()
                            st.rerun()
                            
                        except Exception as e:
                            st.error(f"❌ Error al guardar: {str(e)}")