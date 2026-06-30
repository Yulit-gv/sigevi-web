# utils/estructura_service.py
import os
import zipfile
import io
from datetime import datetime
import streamlit as st

class EstructuraService:
    def __init__(self, ruta_base=None):
        """
        Inicializa el servicio de estructura
        
        Args:
            ruta_base (str): Ruta base donde se crearán las carpetas.
                             Si no se especifica, usa "./estructuras_generadas"
        """
        if ruta_base:
            self.ruta_base = ruta_base
        else:
            self.ruta_base = "./estructuras_generadas"
        
        self.estructura = {
            'Obras': [
                'Lista de Insumos',
                'Cronograma de Ejercicio de Gasto',
                'Requisición de Material'
            ],
            'Compras': [
                'Cotizaciones',
                'Autorización de Compra',
                'Orden de Compra',
                'Solicitud de Pedido'
            ],
            'Gastos': [
                'Materiales',
                'Mano de Obra',
                'Maquinaria',
                'Otros Gastos'
            ],
            'Inventarios': [
                'Recepción de Material',
                'Entradas',
                'Salidas'
            ],
            'Reportes': [
                'Financieros',
                'Operativos',
                'Administrativos'
            ]
        }
    
    def set_ruta_base(self, ruta_base):
        """Actualiza la ruta base"""
        self.ruta_base = ruta_base
    
    def get_estructura(self):
        """Retorna la estructura de carpetas"""
        return self.estructura
    
    def crear_carpeta_empresa(self, nombre_empresa):
        """
        Crea una carpeta para una empresa en el sistema de archivos
        
        Args:
            nombre_empresa (str): Nombre de la empresa
        
        Returns:
            tuple: (éxito, mensaje, ruta_generada)
        """
        try:
            nombre_empresa = self._limpiar_nombre(nombre_empresa)
            ruta_completa = os.path.join(self.ruta_base, nombre_empresa)
            
            if os.path.exists(ruta_completa):
                return True, f"ℹ️ La carpeta ya existe: {ruta_completa}", ruta_completa
            
            os.makedirs(ruta_completa, exist_ok=True)
            return True, f"✅ Carpeta creada: {ruta_completa}", ruta_completa
            
        except Exception as e:
            return False, f"❌ Error: {str(e)}", None
    
    def generar_local(self, nombre_empresa, nombre_proyecto):
        """
        Genera la estructura de carpetas usando la ruta base configurada
        
        Args:
            nombre_empresa (str): Nombre de la empresa
            nombre_proyecto (str): Nombre del proyecto
        
        Returns:
            tuple: (éxito, mensaje, ruta_generada)
        """
        return self.generar_en_ruta(self.ruta_base, nombre_empresa, nombre_proyecto)
    
    def generar_en_ruta(self, ruta_base, nombre_empresa, nombre_proyecto):
        """
        Genera la estructura de carpetas en una ruta específica
        
        Args:
            ruta_base (str): Ruta base donde se crearán las carpetas
            nombre_empresa (str): Nombre de la empresa
            nombre_proyecto (str): Nombre del proyecto
        
        Returns:
            tuple: (éxito, mensaje, ruta_generada)
        """
        try:
            nombre_empresa = self._limpiar_nombre(nombre_empresa)
            nombre_proyecto = self._limpiar_nombre(nombre_proyecto)
            
            ruta_completa = os.path.join(ruta_base, nombre_empresa, nombre_proyecto)
            
            if os.path.exists(ruta_completa):
                return False, f"⚠️ La carpeta '{nombre_proyecto}' ya existe en {ruta_completa}", ruta_completa
            
            os.makedirs(ruta_completa, exist_ok=True)
            
            for carpeta, subcarpetas in self.estructura.items():
                ruta_carpeta = os.path.join(ruta_completa, carpeta)
                os.makedirs(ruta_carpeta, exist_ok=True)
                
                for sub in subcarpetas:
                    ruta_sub = os.path.join(ruta_carpeta, sub)
                    os.makedirs(ruta_sub, exist_ok=True)
            
            self._crear_readme(ruta_completa, nombre_empresa, nombre_proyecto)
            
            return True, f"✅ Estructura creada en: {ruta_completa}", ruta_completa
            
        except Exception as e:
            return False, f"❌ Error: {str(e)}", None
    
    def generar_zip(self, nombre_proyecto, nombre_empresa):
        """
        Genera un archivo ZIP con la estructura de carpetas
        
        Args:
            nombre_proyecto (str): Nombre del proyecto
            nombre_empresa (str): Nombre de la empresa
        
        Returns:
            tuple: (datos_zip, nombre_archivo)
        """
        zip_buffer = io.BytesIO()
        
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            readme_content = self._generar_readme_content(nombre_proyecto, nombre_empresa)
            zip_file.writestr("README.md", readme_content)
            
            for carpeta, subcarpetas in self.estructura.items():
                for sub in subcarpetas:
                    ruta = f"{carpeta}/{sub}/.keep"
                    zip_file.writestr(ruta, "")
        
        zip_data = zip_buffer.getvalue()
        nombre_archivo = f"estructura_{self._limpiar_nombre(nombre_proyecto)}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip"
        
        return zip_data, nombre_archivo
    
    def _crear_readme(self, ruta, empresa, proyecto):
        """Crea un archivo README en la carpeta del proyecto"""
        contenido = self._generar_readme_content(proyecto, empresa)
        
        archivo = os.path.join(ruta, 'README.md')
        with open(archivo, 'w', encoding='utf-8') as f:
            f.write(contenido)
    
    def _generar_readme_content(self, proyecto, empresa):
        """Genera el contenido del README"""
        return f"""# {proyecto}

**Empresa:** {empresa}
**Fecha de generación:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Generado por:** SiGeVI - Sistema de Gestión y Visibilidad Integral

## Estructura del Proyecto

- **Obras/** - Documentación de obra y control de ejecución
  - Lista de Insumos/
  - Cronograma de Ejercicio de Gasto/
  - Requisición de Material/

- **Compras/** - Procesos de compra y cotizaciones
  - Cotizaciones/
  - Autorización de Compra/
  - Orden de Compra/
  - Solicitud de Pedido/

- **Gastos/** - Registro de gastos del proyecto
  - Materiales/
  - Mano de Obra/
  - Maquinaria/
  - Otros Gastos/

- **Inventarios/** - Control de inventario
  - Recepción de Material/
  - Entradas/
  - Salidas/

- **Reportes/** - Reportes y documentos administrativos
  - Financieros/
  - Operativos/
  - Administrativos/

---
*Generado automáticamente por SiGeVI v1.0*
"""
    
    def _limpiar_nombre(self, nombre):
        """Limpia caracteres inválidos para nombres de carpeta"""
        caracteres_invalidos = ['/', '\\', ':', '*', '?', '"', '<', '>', '|']
        for char in caracteres_invalidos:
            nombre = nombre.replace(char, '')
        return nombre.strip()
    
    def regenerar(self, ruta_proyecto):
        """
        Regenera carpetas faltantes en una estructura existente
        
        Args:
            ruta_proyecto (str): Ruta del proyecto
        
        Returns:
            tuple: (éxito, mensaje, carpetas_creadas)
        """
        try:
            if not os.path.exists(ruta_proyecto):
                return False, f"❌ La ruta {ruta_proyecto} no existe", 0
            
            carpetas_creadas = 0
            
            for carpeta, subcarpetas in self.estructura.items():
                ruta_carpeta = os.path.join(ruta_proyecto, carpeta)
                if not os.path.exists(ruta_carpeta):
                    os.makedirs(ruta_carpeta, exist_ok=True)
                    carpetas_creadas += 1
                
                for sub in subcarpetas:
                    ruta_sub = os.path.join(ruta_carpeta, sub)
                    if not os.path.exists(ruta_sub):
                        os.makedirs(ruta_sub, exist_ok=True)
                        carpetas_creadas += 1
            
            if carpetas_creadas == 0:
                return True, "ℹ️ La estructura está completa, no hay carpetas faltantes", 0
            
            return True, f"✅ Estructura regenerada. {carpetas_creadas} carpetas creadas", carpetas_creadas
            
        except Exception as e:
            return False, f"❌ Error: {str(e)}", 0