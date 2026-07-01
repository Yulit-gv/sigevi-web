# utils/excel_service.py
import pandas as pd
import os
import tempfile
from datetime import datetime
import streamlit as st

class ExcelService:
    def __init__(self, ruta_base=None):
        """
        Inicializa el servicio de Excel
        
        Args:
            ruta_base (str): Ruta base donde se guardarán los archivos.
        """
        # Detectar si estamos en Streamlit Cloud
        in_streamlit_cloud = os.path.exists('/mount/src/')
        
        if ruta_base:
            self.data_folder = ruta_base
        else:
            if in_streamlit_cloud:
                # En Streamlit Cloud: usar carpeta temporal con permisos
                self.data_folder = os.path.join(tempfile.gettempdir(), 'sigevi_data')
            else:
                # En local: usar carpeta data
                self.data_folder = "data"
        
        self._ensure_data_folder()
    
    def _ensure_data_folder(self):
        """Asegura que la carpeta data existe"""
        try:
            if not os.path.exists(self.data_folder):
                os.makedirs(self.data_folder, exist_ok=True)
        except Exception as e:
            # Si no se puede crear, usar una carpeta temporal
            import tempfile
            self.data_folder = tempfile.gettempdir()
            st.warning(f"⚠️ Usando carpeta temporal: {self.data_folder}")
    
    def _get_file_path(self, filename):
        """Obtiene la ruta completa de un archivo"""
        return os.path.join(self.data_folder, filename)
    
    # ========== EMPRESAS ==========
    
    def get_empresas(self):
        """Obtiene todas las empresas"""
        file_path = self._get_file_path("Empresas.xlsx")
        if not os.path.exists(file_path):
            return pd.DataFrame()
        
        try:
            df = pd.read_excel(file_path, sheet_name="Empresas", dtype=str)
            return df
        except Exception as e:
            st.error(f"❌ Error al leer empresas: {str(e)}")
            return pd.DataFrame()
    
    def save_empresa(self, empresa_data):
        """Guarda una nueva empresa"""
        file_path = self._get_file_path("Empresas.xlsx")
        
        df = self.get_empresas()
        
        if df.empty:
            new_id = 1
        else:
            if 'ID' not in df.columns:
                df['ID'] = range(1, len(df) + 1)
            new_id = df['ID'].astype(int).max() + 1
        
        new_row = {
            'ID': new_id,
            'Nombre': empresa_data.get('nombre', ''),
            'Tipo_Persona': empresa_data.get('tipo_persona', ''),
            'RFC': empresa_data.get('rfc', ''),
            'Regimen_Fiscal': empresa_data.get('regimen_fiscal', ''),
            'Direccion': empresa_data.get('direccion', ''),
            'Giro_Principal': empresa_data.get('giro_principal', ''),
            'Representante_Legal': empresa_data.get('representante_legal', ''),
            'Fecha_Registro': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        new_df = pd.DataFrame([new_row])
        df = pd.concat([df, new_df], ignore_index=True)
        
        try:
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name="Empresas", index=False)
            return new_id
        except Exception as e:
            st.error(f"❌ Error al guardar: {str(e)}")
            return None
    
    def empresa_existe(self, nombre):
        """Verifica si una empresa ya existe por nombre"""
        df = self.get_empresas()
        if df.empty:
            return False
        return nombre.strip().lower() in df['Nombre'].str.lower().values
    
    def get_empresa_by_id(self, empresa_id):
        """Obtiene una empresa por ID"""
        df = self.get_empresas()
        if df.empty:
            return None
        try:
            empresa = df[df['ID'].astype(int) == empresa_id]
            if empresa.empty:
                return None
            return empresa.iloc[0].to_dict()
        except:
            return None
    
    # ========== PROYECTOS ==========
    
    def get_proyectos(self):
        """Obtiene todos los proyectos"""
        file_path = self._get_file_path("Proyectos.xlsx")
        if not os.path.exists(file_path):
            return pd.DataFrame()
        
        try:
            df = pd.read_excel(file_path, sheet_name="Proyectos", dtype=str)
            return df
        except Exception as e:
            st.error(f"❌ Error al leer proyectos: {str(e)}")
            return pd.DataFrame()
    
    def get_proyectos_by_empresa(self, empresa_id):
        """Obtiene proyectos de una empresa específica"""
        df = self.get_proyectos()
        if df.empty:
            return pd.DataFrame()
        try:
            return df[df['Empresa_ID'].astype(int) == empresa_id]
        except:
            return pd.DataFrame()
    
    def save_proyecto(self, proyecto_data):
        """Guarda un nuevo proyecto"""
        file_path = self._get_file_path("Proyectos.xlsx")
        
        df = self.get_proyectos()
        
        if df.empty:
            new_id = 1
        else:
            if 'ID' not in df.columns:
                df['ID'] = range(1, len(df) + 1)
            new_id = df['ID'].astype(int).max() + 1
        
        new_row = {
            'ID': new_id,
            'Nombre': proyecto_data.get('nombre', ''),
            'Empresa_ID': proyecto_data.get('empresa_id', ''),
            'Descripcion': proyecto_data.get('descripcion', ''),
            'Fecha_Inicio': proyecto_data.get('fecha_inicio', ''),
            'Fecha_Fin': proyecto_data.get('fecha_fin', ''),
            'Carpeta_Ruta': proyecto_data.get('carpeta_ruta', ''),
            'Fecha_Registro': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        new_df = pd.DataFrame([new_row])
        df = pd.concat([df, new_df], ignore_index=True)
        
        try:
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name="Proyectos", index=False)
            return new_id
        except Exception as e:
            st.error(f"❌ Error al guardar: {str(e)}")
            return None
    
    def proyecto_existe(self, nombre, empresa_id):
        """Verifica si un proyecto ya existe para una empresa"""
        df = self.get_proyectos()
        if df.empty:
            return False
        
        try:
            empresa_proyectos = df[df['Empresa_ID'].astype(int) == empresa_id]
            if empresa_proyectos.empty:
                return False
            return nombre.strip().lower() in empresa_proyectos['Nombre'].str.lower().values
        except:
            return False
    
    def get_proyecto_by_id(self, proyecto_id):
        """Obtiene un proyecto por ID"""
        df = self.get_proyectos()
        if df.empty:
            return None
        try:
            proyecto = df[df['ID'].astype(int) == proyecto_id]
            if proyecto.empty:
                return None
            return proyecto.iloc[0].to_dict()
        except:
            return None
    
    # ========== BITÁCORA ==========
    
    def registrar_bitacora(self, accion, modulo, usuario="Sistema", detalles=""):
        """Registra una acción en la bitácora"""
        file_path = self._get_file_path("Bitacora.xlsx")
        
        if os.path.exists(file_path):
            try:
                df = pd.read_excel(file_path, sheet_name="Bitacora", dtype=str)
                if 'ID' not in df.columns:
                    df['ID'] = range(1, len(df) + 1)
                new_id = df['ID'].astype(int).max() + 1
            except:
                df = pd.DataFrame()
                new_id = 1
        else:
            df = pd.DataFrame()
            new_id = 1
        
        new_row = {
            'ID': new_id,
            'Fecha': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'Usuario': usuario,
            'Accion': accion,
            'Modulo': modulo,
            'Detalles': detalles
        }
        
        new_df = pd.DataFrame([new_row])
        df = pd.concat([df, new_df], ignore_index=True)
        
        try:
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name="Bitacora", index=False)
        except Exception as e:
            st.error(f"❌ Error al guardar bitácora: {str(e)}")
    
    def get_bitacora(self, limit=10):
        """Obtiene las últimas acciones de la bitácora"""
        file_path = self._get_file_path("Bitacora.xlsx")
        if not os.path.exists(file_path):
            return pd.DataFrame()
        
        try:
            df = pd.read_excel(file_path, sheet_name="Bitacora", dtype=str)
            if df.empty:
                return df
            df = df.sort_values('Fecha', ascending=False)
            return df.head(limit)
        except:
            return pd.DataFrame()
    
    # ========== REPORTES Y ARCHIVOS ==========
    
    def generar_archivo_empresa(self, empresa_id):
        """Genera un archivo Excel con la información de una empresa específica"""
        try:
            df = self.get_empresas()
            if df.empty:
                return False, "No hay empresas registradas", None
            
            empresa = df[df['ID'].astype(int) == empresa_id]
            if empresa.empty:
                return False, f"No se encontró la empresa con ID {empresa_id}", None
            
            df_projekty = self.get_proyectos_by_empresa(empresa_id)
            
            nombre_empresa = empresa.iloc[0]['Nombre'].replace(' ', '_')
            file_path = self._get_file_path(f"Empresa_{nombre_empresa}_{datetime.now().strftime('%Y%m%d')}.xlsx")
            
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                df_empresa = empresa.copy()
                df_empresa.to_excel(writer, sheet_name="Informacion_Empresa", index=False)
                
                if not df_projekty.empty:
                    df_projekty.to_excel(writer, sheet_name="Proyectos", index=False)
                else:
                    pd.DataFrame({"Mensaje": ["No hay proyectos registrados para esta empresa"]}).to_excel(
                        writer, sheet_name="Proyectos", index=False
                    )
            
            return True, f"✅ Archivo generado: {file_path}", file_path
            
        except Exception as e:
            return False, f"❌ Error al generar archivo: {str(e)}", None
    
    def generar_reporte_general(self):
        """Genera un reporte general con todas las empresas y sus proyectos"""
        try:
            df_empresas = self.get_empresas()
            df_proyectos = self.get_proyectos()
            
            if df_empresas.empty:
                return False, "No hay empresas registradas para generar el reporte", None
            
            file_path = self._get_file_path(f"Reporte_General_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx")
            
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                # Hoja 1: Resumen de empresas
                df_resumen = df_empresas[['ID', 'Nombre', 'Tipo_Persona', 'RFC', 'Regimen_Fiscal', 'Fecha_Registro']].copy()
                df_resumen.columns = ['ID', 'Empresa', 'Tipo', 'RFC', 'Régimen Fiscal', 'Fecha Registro']
                df_resumen.to_excel(writer, sheet_name="Resumen_Empresas", index=False)
                
                # Hoja 2: Detalle de proyectos por empresa
                if not df_proyectos.empty:
                    df_proyectos_con_empresa = df_proyectos.copy()
                    empresas_dict = {}
                    for _, row in df_empresas.iterrows():
                        try:
                            empresas_dict[int(row['ID'])] = row['Nombre']
                        except:
                            pass
                    
                    df_proyectos_con_empresa['Empresa'] = df_proyectos_con_empresa['Empresa_ID'].astype(str).map(
                        lambda x: empresas_dict.get(int(x), 'No encontrada') if x.isdigit() else 'No encontrada'
                    )
                    
                    df_proyectos_export = df_proyectos_con_empresa[['Empresa', 'Nombre', 'Descripcion', 'Fecha_Inicio', 'Fecha_Fin']]
                    df_proyectos_export.columns = ['Empresa', 'Proyecto', 'Descripción', 'Inicio', 'Fin']
                    df_proyectos_export.to_excel(writer, sheet_name="Proyectos", index=False)
                else:
                    pd.DataFrame({"Mensaje": ["No hay proyectos registrados"]}).to_excel(
                        writer, sheet_name="Proyectos", index=False
                    )
                
                # Hoja 3: Resumen estadístico
                stats = {
                    'Indicador': ['Total de Empresas', 'Total de Proyectos', 'Empresas con Proyectos'],
                    'Valor': [
                        len(df_empresas),
                        len(df_proyectos),
                        len(df_empresas[df_empresas['ID'].isin(df_proyectos['Empresa_ID'].astype(int))]) if not df_proyectos.empty else 0
                    ]
                }
                df_stats = pd.DataFrame(stats)
                df_stats.to_excel(writer, sheet_name="Estadisticas", index=False)
            
            return True, f"✅ Reporte generado: {file_path}", file_path
            
        except Exception as e:
            return False, f"❌ Error al generar reporte: {str(e)}", None