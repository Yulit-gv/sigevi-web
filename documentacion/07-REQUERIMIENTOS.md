# 📋 Requerimientos del Sistema

Este documento contiene los requerimientos funcionales y no funcionales del **Sistema de Gestión y Visualización Interno (SiGeVI)** para su primera versión, enfocada en la generación de estructuras de carpetas.

---

## 🎯 Visión del Proyecto

**SiGeVI** es un sistema integral para la gestión y control de operaciones en empresas constructoras, permitiendo centralizar información, mejorar la trazabilidad operativa y facilitar la toma de decisiones mediante datos confiables y en tiempo real, a través de una plataforma web accesible desde cualquier lugar.

---

## 📌 Alcance de la Versión 1.0

Esta primera versión se enfoca en:

- ✅ Registro de empresas
- ✅ Registro de proyectos
- ✅ Generación automática de estructuras de carpetas en ubicación local
- ✅ Copia de plantillas
- ✅ Organización documental inicial
- ✅ Almacenamiento de datos en Excel

---

## 🔧 Requerimientos Funcionales (RF)

### EMPRESAS

| ID | Requerimiento | Descripción |
|----|---------------|-------------|
| **RAC001** | Registro de empresa | El sistema debe permitir registrar una empresa a través de la plataforma web. |
| **RAC002** | Formulario de registro de empresa | El sistema debe desplegar un formulario web para la captura de la información de una nueva empresa. |
| **RAC003** | Captura de nombre de empresa | El sistema debe solicitar el nombre de la empresa como dato obligatorio a través de un campo de texto. Este nombre debe contemplar que puede llevar caracteres como espacios, comas, puntos y números, etcétera. |
| **RAC004** | Captura de tipo de RFC | El sistema debe permitir registrar el tipo de RFC como dato obligatorio a través de una lista con dos opciones: Persona Física y Persona Moral. |
| **RAC005** | Captura de RFC para persona moral | Para la persona moral debe contemplar 3 letras, 6 números, y 3 que pueden ser números o letras. En total deben ser 12 caracteres. |
| **RAC006** | Captura de RFC para persona física | Para la persona física debe contemplar 4 letras, 6 números, y 3 que pueden ser números o letras. En total deben ser 13 caracteres. |
| **RAC007** | Captura de régimen fiscal | El sistema debe permitir registrar el régimen fiscal como dato obligatorio a través de una lista de opciones: 601, 602, 612, 626. |
| **RAC008** | Captura de dirección | El sistema debe permitir registrar la dirección como dato obligatorio a través de un área de texto. |
| **RAC009** | Captura de giro principal | El sistema debe permitir registrar el giro principal como dato obligatorio a través de un área de texto. |
| **RAC010** | Captura de representante legal | El sistema debe permitir registrar el nombre del representante legal como dato obligatorio. |
| **RAC011** | Confirmación de registro de empresa | El sistema debe mostrar una ventana de confirmación antes de guardar el registro en el Excel. |
| **RAC012** | Validación de empresa existente | El sistema debe consultar el archivo Excel para validar que la empresa no exista previamente (por nombre). |
| **RAC013** | Registro de carpeta asociada a empresa | El sistema debe registrar la relación de la carpeta asociada a la empresa en el archivo Excel. |
| **RAC014** | Generación de archivo de información de empresa | El sistema debe generar un archivo Excel con la información general de la empresa con formato profesional. |
| **RAC015** | Confirmación de registro exitoso de empresa | El sistema debe mostrar un mensaje de confirmación en pantalla tras el registro exitoso. |

---

### PROYECTOS

| ID | Requerimiento | Descripción |
|----|---------------|-------------|
| **RAC016** | Registro de proyecto | El sistema debe permitir registrar proyectos mediante la interfaz web. |
| **RAC017** | Consulta de proyectos | El sistema debe mostrar una lista de proyectos registrados. |
| **RAC018** | Formulario de registro de proyecto | El sistema debe mostrar un formulario web para la captura del proyecto. |
| **RAC019** | Selección de empresa para proyecto | El sistema debe permitir seleccionar la empresa desde un catálogo filtrable antes de crear el proyecto. |
| **RAC020** | Asociación de proyecto a empresa | El sistema debe asociar cada proyecto a una empresa registrada en el archivo Excel. |
| **RAC021** | Captura de nombre del proyecto | El sistema debe permitir capturar el nombre del proyecto mediante un campo de texto. |
| **RAC022** | Captura de descripción del proyecto | El sistema debe permitir capturar la descripción del proyecto mediante un área de texto. |
| **RAC023** | Captura de fecha de inicio del proyecto | El sistema debe permitir capturar la fecha de inicio del proyecto mediante un campo de fecha. |
| **RAC024** | Captura de fecha final del proyecto | El sistema debe permitir capturar la fecha final del proyecto mediante un campo de fecha. |
| **RAC025** | Confirmación de registro de proyecto | El sistema debe solicitar confirmación antes de crear el proyecto. |
| **RAC026** | Validación de proyecto existente | El sistema debe validar en el archivo Excel que el proyecto no exista previamente (por nombre y empresa). |
| **RAC027** | Relación única del proyecto | El sistema debe garantizar la integridad referencial del proyecto hacia una única empresa. |
| **RAC028** | Generación de estructura de carpetas del proyecto | El sistema debe definir la estructura de carpetas del proyecto en el sistema de archivos. |
| **RAC029** | Generación de estructura documental estándar | El sistema debe definir la estructura documental estándar de SiGeVI al registrar el proyecto. |
| **RAC030** | Confirmación de registro exitoso de proyecto | El sistema debe mostrar un mensaje de confirmación tras el registro del proyecto. |

---

### ESTRUCTURA DE CARPETAS

| ID | Requerimiento | Descripción |
|----|---------------|-------------|
| **RAC031** | Generación de estructura en ubicación definida | El sistema debe generar la estructura de carpetas en la ubicación predefinida `C:\Grupo Constructor\SiGeVI_Control\`. |
| **RAC032** | Descarga de estructura en ZIP | El sistema debe permitir al usuario descargar la estructura completa en formato ZIP como alternativa. |
| **RAC033** | Archivo README del proyecto | El sistema debe generar un archivo README.md en la raíz de la carpeta del proyecto con información del mismo y su estructura. |
| **RAC034** | Verificación de estructura existente | El sistema debe validar si la estructura ya existe antes de intentar crearla. |
| **RAC035** | Creación de carpeta Obras | El sistema debe crear la carpeta "Obras". |
| **RAC036** | Creación de subcarpeta Lista de Insumos | El sistema debe crear la subcarpeta "Lista de Insumos". |
| **RAC037** | Creación de subcarpeta Cronograma de Trabajo | El sistema debe crear la subcarpeta "Cronograma de Ejercicio de Gasto". |
| **RAC038** | Creación de subcarpeta Requisición de Material | El sistema debe crear la subcarpeta "Requisición de Material". |
| **RAC039** | Creación de carpeta Compras | El sistema debe crear la carpeta principal "Compras". |
| **RAC040** | Creación de subcarpeta Cotizaciones | El sistema debe crear la subcarpeta "Cotizaciones". |
| **RAC041** | Creación de subcarpeta Autorización de Compra | El sistema debe crear la subcarpeta "Autorización de Compra". |
| **RAC042** | Creación de subcarpeta Orden de Compra | El sistema debe crear la subcarpeta "Orden de Compra". |
| **RAC043** | Creación de subcarpeta Solicitud de Pedido | El sistema debe crear la subcarpeta "Solicitud de Pedido". |
| **RAC044** | Creación de carpeta Gastos | El sistema debe crear la carpeta principal "Gastos". |
| **RAC045** | Creación de subcarpeta Materiales | El sistema debe crear la subcarpeta "Materiales". |
| **RAC046** | Creación de subcarpeta Mano de Obra | El sistema debe crear la subcarpeta "Mano de Obra". |
| **RAC047** | Creación de subcarpeta Maquinaria | El sistema debe crear la subcarpeta "Maquinaria". |
| **RAC048** | Creación de subcarpeta Otros Gastos | El sistema debe crear la subcarpeta "Otros Gastos". |
| **RAC049** | Creación de carpeta Inventarios | El sistema debe crear la carpeta principal "Inventarios". |
| **RAC050** | Creación de subcarpeta Recepción de Material | El sistema debe crear la subcarpeta "Recepción de Material". |
| **RAC051** | Creación de subcarpeta Entradas | El sistema debe crear la subcarpeta "Entradas". |
| **RAC052** | Creación de subcarpeta Salidas | El sistema debe crear la subcarpeta "Salidas". |
| **RAC053** | Creación de carpeta Reportes | El sistema debe crear la carpeta principal "Reportes". |
| **RAC054** | Creación de subcarpeta Financieros | El sistema debe crear la subcarpeta "Financieros". |
| **RAC055** | Creación de subcarpeta Operativos | El sistema debe crear la subcarpeta "Operativos". |
| **RAC056** | Creación de subcarpeta Administrativos | El sistema debe crear la subcarpeta "Administrativos". |

---

### ALMACENAMIENTO EN EXCEL

| ID | Requerimiento | Descripción |
|----|---------------|-------------|
| **RAC057** | Registro de empresa en Excel | El sistema debe guardar los datos de la empresa en un archivo Excel con formato profesional en la carpeta `C:\Grupo Constructor\SiGeVI_Control\Empresa\`. |
| **RAC058** | Registro de proyecto en Excel | El sistema debe guardar los datos del proyecto en una hoja nueva del archivo Excel de la empresa. |
| **RAC059** | Validación de empresa en Excel | El sistema debe validar la existencia de una empresa en el archivo Excel antes de registrar un proyecto. |
| **RAC060** | Validación de proyecto en Excel | El sistema debe validar que un proyecto no esté duplicado en el archivo Excel. |
| **RAC061** | Generación de reporte en Excel | El sistema debe generar un reporte en Excel con la información general de la empresa y todos sus proyectos. |

---

### PLANTILLAS

| ID | Requerimiento | Descripción |
|----|---------------|-------------|
| **RAC062** | Definición de carpeta de plantillas | El sistema debe utilizar una ubicación predefinida para almacenar las plantillas maestras. |
| **RAC063** | Protección de plantillas maestras | El sistema no debe modificar las plantillas originales almacenadas en la carpeta; solo debe copiarlas. |
| **RAC064** | Copia de plantillas | El sistema debe generar copias de las plantillas al crear una nueva estructura de proyecto. |
| **RAC065** | Asociación de plantillas a carpetas | El sistema debe copiar las plantillas en la carpeta correspondiente según su tipo. |
| **RAC066** | Formatos soportados XLSX | El sistema debe permitir almacenar y copiar archivos en formato XLSX. |
| **RAC067** | Formatos soportados PDF | El sistema debe permitir almacenar y copiar archivos en formato PDF. |

---

### EXPERIENCIA DE USUARIO

| ID | Requerimiento | Descripción |
|----|---------------|-------------|
| **RAC068** | Feedback en tiempo real | El sistema debe mostrar indicadores de progreso (spinners, barras) durante la generación de estructuras. |
| **RAC069** | Mensajes de error claros | El sistema debe mostrar mensajes de error específicos y accionables. |
| **RAC070** | Confirmación visual | El sistema debe usar colores (verde/rojo) y notificaciones para confirmar acciones. |
| **RAC071** | Navegación intuitiva | El sistema debe tener un menú de navegación claro y consistente en todas las páginas. |

---

## ⚙️ Requerimientos No Funcionales (RNF)

| ID | Requerimiento | Descripción |
|----|---------------|-------------|
| **RAC072** | Interfaz intuitiva | La interfaz web debe ser simple, responsiva y fácil de utilizar, con navegación clara. |
| **RAC073** | Consistencia | La estructura generada debe mantenerse idéntica para todos los proyectos y usuarios. |
| **RAC074** | Escalabilidad | El sistema debe soportar múltiples empresas y proyectos sin degradar el rendimiento. |
| **RAC075** | Mantenibilidad | La estructura de carpetas y las configuraciones deben poder modificarse en futuras versiones del sistema. |
| **RAC076** | Accesibilidad | La interfaz debe ser accesible y funcional en navegadores modernos (Chrome, Firefox, Edge, Safari). |
| **RAC077** | Responsividad | La interfaz debe adaptarse correctamente a dispositivos de escritorio, tablets y móviles. |

---

## 🚫 Restricciones del Sistema

| ID | Restricción | Descripción |
|----|-------------|-------------|
| **RAC078** | Fuera de alcance del sistema | El sistema no incluye: flujos de aprobación, gestión avanzada de documentos, automatización financiera, control de inventario en tiempo real, generación automática de reportes, lectura y procesamiento de archivos Excel. |
| **RAC079** | Dependencias externas | El sistema depende de la existencia de Microsoft Excel o compatible para abrir los archivos generados. |
| **RAC080** | Usuarios concurrentes | El sistema debe soportar al menos 10 usuarios concurrentes. |
| **RAC081** | Ruta base fija | El sistema utilizará la ruta base predefinida `C:\Grupo Constructor\SiGeVI_Control\` sin opción de configuración en esta versión. |

---

## 📌 Supuestos del Proyecto

| ID | Supuesto | Descripción |
|----|----------|-------------|
| **RAC082** | Acceso a sistema de archivos | La ruta `C:\Grupo Constructor\SiGeVI_Control\` existe y es accesible para el sistema. |
| **RAC083** | Permisos de usuario | Los usuarios cuentan con permisos de escritura sobre la ubicación donde se crearán las carpetas. |
| **RAC084** | Administración de plantillas | Las plantillas maestras serán administradas fuera del sistema y estarán disponibles antes de la puesta en producción. |
| **RAC085** | Estructura común | La estructura base de carpetas será común para todos los proyectos. |
| **RAC086** | Conexión a internet | Los usuarios tendrán conexión a internet para acceder a la aplicación web. |
| **RAC087** | Navegador compatible | Los usuarios utilizarán navegadores modernos para acceder al sistema. |
| **RAC088** | Excel instalado o compatible | Los usuarios tendrán acceso a Microsoft Excel o un programa compatible para abrir los archivos generados. |

---

## 🎯 Fuera del Alcance Actual

SiGeVI aún no es un sistema completo de gestión de obra y no contempla:

- Procesos operativos avanzados
- Flujos de aprobación
- Gestión avanzada de documentos
- Automatización financiera
- Control de inventario en tiempo real
- Generación automática de reportes
- Lectura y procesamiento de archivos Excel
- Múltiples roles y permisos avanzados
- Conexión con SharePoint

---

## 📊 Resumen de Requerimientos

| Categoría | Cantidad |
|-----------|----------|
| Requerimientos Funcionales | 71 |
| Requerimientos No Funcionales | 6 |
| Restricciones | 4 |
| Supuestos | 7 |
| **Total** | **88** |

---

## 🔗 Enlaces de Interés

- [Casos de Uso](./08-CASOS-USO.md)
- [Estructura de Trabajo](./01-ESTRUCTURA-TRABAJO.md)
- [Flujo de Trabajo](./03-FLUJO-TRABAJO.md)

---

> **📌 Nota:** Este documento es la base para el desarrollo de SiGeVI. Cualquier cambio en los requerimientos debe ser aprobado por el Analista de Sistemas y el Product Owner.

---

**Última actualización:** [Fecha de creación]  
**Versión:** 1.0.0  
**Documento basado en:** Requerimientos Funcionales_V5.2

---

[⬅️ Volver al README](./README.md)