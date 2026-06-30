# 📖 Casos de Uso del Sistema

Este documento contiene los casos de uso del **Sistema de Gestión y Visualización Interno (SiGeVI)** para su primera versión, enfocada en la generación de estructuras de carpetas.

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

## 👤 Actores del Sistema

| Actor | Descripción |
|-------|-------------|
| **Usuario** | Persona que interactúa con el sistema a través de la interfaz web |
| **Sistema** | El propio sistema que ejecuta procesos automatizados |

---

## 🏢 CASOS DE USO - EMPRESAS

### CU001: Registrar empresa

**Descripción:** El usuario registra una nueva empresa en el sistema.

**Actor:** Usuario

**Precondiciones:**
- El usuario ha iniciado sesión en el sistema
- La carpeta `C:\Grupo Constructor\SiGeVI_Control\` existe

**Flujo Principal:**
1. El usuario navega a la sección "Empresas"
2. El usuario selecciona la opción "Registrar Empresa"
3. El sistema despliega el formulario de registro de empresa
4. El usuario captura el nombre de la empresa
5. El usuario selecciona el tipo de RFC (Persona Física o Persona Moral)
6. El usuario captura el RFC según el tipo seleccionado
7. El usuario selecciona el régimen fiscal
8. El usuario captura la dirección
9. El usuario captura el giro principal
10. El usuario captura el representante legal
11. El usuario hace clic en "Guardar"
12. El sistema muestra una ventana de confirmación con los datos capturados
13. El usuario confirma el registro
14. El sistema valida que la empresa no exista previamente en el Excel
15. El sistema guarda los datos en el archivo Excel
16. El sistema crea la carpeta de la empresa
17. El sistema registra la acción en la bitácora
18. El sistema muestra un mensaje de confirmación exitosa

**Flujo Alternativo:**
- **Paso 4:** Si el nombre está vacío, el sistema muestra error: "El nombre de la empresa es obligatorio"
- **Paso 5-6:** Si el RFC no cumple con el formato, el sistema muestra error específico
- **Paso 7:** Si no se selecciona régimen fiscal, el sistema muestra error
- **Paso 13:** Si el usuario cancela, se regresa al formulario
- **Paso 14:** Si la empresa ya existe, el sistema muestra error: "La empresa [nombre] ya está registrada"

---

### CU002: Consultar empresas

**Descripción:** El usuario consulta el listado de empresas registradas.

**Actor:** Usuario

**Precondiciones:**
- Existe al menos una empresa registrada

**Flujo Principal:**
1. El usuario navega a la sección "Empresas"
2. El sistema consulta el archivo Excel
3. El sistema muestra el listado de empresas registradas
4. El usuario puede visualizar los datos de cada empresa

**Flujo Alternativo:**
- **Paso 2:** Si no hay empresas registradas, el sistema muestra mensaje: "No hay empresas registradas"

---

### CU003: Validar empresa existente

**Descripción:** El sistema valida si una empresa ya está registrada antes de crear una nueva.

**Actor:** Sistema

**Precondiciones:**
- El archivo Excel de empresas existe

**Flujo Principal:**
1. El usuario captura el nombre de la empresa
2. El sistema busca en el archivo Excel
3. El sistema verifica si el nombre ya existe
4. El sistema retorna el resultado de la validación

**Flujo Alternativo:**
- **Paso 3:** Si el nombre existe, el sistema muestra mensaje de error y no permite continuar

---

### CU004: Generar archivo Excel de empresa

**Descripción:** El sistema genera un archivo Excel con formato profesional con los datos de la empresa.

**Actor:** Sistema

**Precondiciones:**
- La empresa ha sido registrada exitosamente
- La carpeta `C:\Grupo Constructor\SiGeVI_Control\Empresa\` existe

**Flujo Principal:**
1. El sistema crea el archivo `Informacion_Empresa.xlsx`
2. El sistema aplica formato profesional (encabezados, colores, bordes)
3. El sistema guarda los datos en la Hoja 1 "Empresa"
4. El sistema guarda el archivo en la ubicación correspondiente
5. El sistema registra la acción en la bitácora

---

### CU005: Crear carpeta de empresa

**Descripción:** El sistema crea la carpeta asociada a la empresa.

**Actor:** Sistema

**Precondiciones:**
- La empresa ha sido registrada exitosamente

**Flujo Principal:**
1. El sistema genera la ruta: `C:\Grupo Constructor\SiGeVI_Control\Empresa\[Nombre_Empresa]\`
2. El sistema verifica si la carpeta existe
3. El sistema crea la carpeta
4. El sistema registra la ruta en el Excel
5. El sistema registra la acción en la bitácora

**Flujo Alternativo:**
- **Paso 2:** Si la carpeta ya existe, el sistema muestra mensaje de advertencia y continúa

---

## 🏗️ CASOS DE USO - PROYECTOS

### CU006: Registrar proyecto

**Descripción:** El usuario registra un nuevo proyecto asociado a una empresa.

**Actor:** Usuario

**Precondiciones:**
- Existe al menos una empresa registrada
- La carpeta base `C:\Grupo Constructor\SiGeVI_Control\` existe

**Flujo Principal:**
1. El usuario navega a la sección "Proyectos"
2. El usuario selecciona la opción "Registrar Proyecto"
3. El sistema despliega el formulario de registro de proyecto
4. El usuario selecciona la empresa del catálogo
5. El usuario captura el nombre del proyecto
6. El usuario captura la descripción del proyecto
7. El usuario selecciona la fecha de inicio
8. El usuario selecciona la fecha final
9. El usuario hace clic en "Guardar"
10. El sistema muestra una ventana de confirmación con los datos capturados
11. El usuario confirma el registro
12. El sistema valida que el proyecto no exista previamente en el Excel
13. El sistema guarda los datos en una hoja nueva del Excel
14. El sistema crea la estructura de carpetas del proyecto
15. El sistema genera el archivo README.md
16. El sistema registra la acción en la bitácora
17. El sistema muestra un mensaje de confirmación exitosa

**Flujo Alternativo:**
- **Paso 4:** Si no hay empresas registradas, el sistema muestra mensaje: "Primero debe registrar una empresa"
- **Paso 5:** Si el nombre está vacío, el sistema muestra error: "El nombre del proyecto es obligatorio"
- **Paso 6:** Si la descripción está vacía, el sistema muestra error: "La descripción es obligatoria"
- **Paso 7:** Si la fecha de inicio está vacía o es futura, el sistema muestra error
- **Paso 8:** Si la fecha final es anterior a la fecha de inicio, el sistema muestra error
- **Paso 11:** Si el usuario cancela, se regresa al formulario
- **Paso 12:** Si el proyecto ya existe, el sistema muestra error: "El proyecto [nombre] ya está registrado para la empresa [empresa]"

---

### CU007: Consultar proyectos

**Descripción:** El usuario consulta el listado de proyectos registrados.

**Actor:** Usuario

**Precondiciones:**
- Existe al menos un proyecto registrado

**Flujo Principal:**
1. El usuario navega a la sección "Proyectos"
2. El sistema consulta el archivo Excel
3. El sistema muestra el listado de proyectos registrados
4. El usuario puede filtrar proyectos por empresa
5. El usuario puede ver los detalles de cada proyecto

**Flujo Alternativo:**
- **Paso 2:** Si no hay proyectos registrados, el sistema muestra mensaje: "No hay proyectos registrados"

---

### CU008: Seleccionar empresa para proyecto

**Descripción:** El usuario selecciona la empresa a la que se asociará el proyecto.

**Actor:** Usuario

**Precondiciones:**
- Existen empresas registradas en el sistema

**Flujo Principal:**
1. El usuario accede al formulario de registro de proyecto
2. El sistema consulta el Excel y obtiene el listado de empresas
3. El sistema muestra el catálogo de empresas
4. El usuario selecciona la empresa deseada
5. El sistema asocia la empresa al proyecto

**Flujo Alternativo:**
- **Paso 3:** Si no hay empresas registradas, el sistema muestra mensaje y deshabilita el botón "Guardar"

---

### CU009: Validar proyecto existente

**Descripción:** El sistema valida si un proyecto ya está registrado (por nombre y empresa).

**Actor:** Sistema

**Precondiciones:**
- El archivo Excel de empresas existe
- Se ha seleccionado una empresa

**Flujo Principal:**
1. El usuario captura el nombre del proyecto
2. El sistema busca en todas las hojas del Excel
3. El sistema verifica si existe coincidencia de nombre y empresa
4. El sistema retorna el resultado de la validación

**Flujo Alternativo:**
- **Paso 3:** Si el proyecto existe, el sistema muestra mensaje de error y no permite continuar

---

### CU010: Generar estructura de carpetas del proyecto

**Descripción:** El sistema genera la estructura completa de carpetas para el proyecto.

**Actor:** Sistema

**Precondiciones:**
- El proyecto ha sido registrado exitosamente

**Flujo Principal:**
1. El sistema valida la ruta base: `C:\Grupo Constructor\SiGeVI_Control\Proyectos\`
2. El sistema crea la carpeta base del proyecto: `[Nombre_Proyecto]\`
3. El sistema crea la subcarpeta "Obras"
4. El sistema crea la subcarpeta "Obras\Lista de Insumos"
5. El sistema crea la subcarpeta "Obras\Cronograma de Ejercicio de Gasto"
6. El sistema crea la subcarpeta "Obras\Requisición de Material"
7. El sistema crea la subcarpeta "Compras"
8. El sistema crea la subcarpeta "Compras\Cotizaciones"
9. El sistema crea la subcarpeta "Compras\Autorización de Compra"
10. El sistema crea la subcarpeta "Compras\Orden de Compra"
11. El sistema crea la subcarpeta "Compras\Solicitud de Pedido"
12. El sistema crea la subcarpeta "Gastos"
13. El sistema crea la subcarpeta "Gastos\Materiales"
14. El sistema crea la subcarpeta "Gastos\Mano de Obra"
15. El sistema crea la subcarpeta "Gastos\Maquinaria"
16. El sistema crea la subcarpeta "Gastos\Otros Gastos"
17. El sistema crea la subcarpeta "Inventarios"
18. El sistema crea la subcarpeta "Inventarios\Recepción de Material"
19. El sistema crea la subcarpeta "Inventarios\Entradas"
20. El sistema crea la subcarpeta "Inventarios\Salidas"
21. El sistema crea la subcarpeta "Reportes"
22. El sistema crea la subcarpeta "Reportes\Financieros"
23. El sistema crea la subcarpeta "Reportes\Operativos"
24. El sistema crea la subcarpeta "Reportes\Administrativos"
25. El sistema registra la acción en la bitácora

**Flujo Alternativo:**
- **Paso 1:** Si la ruta no existe, el sistema la crea
- **Paso 2-24:** Si alguna carpeta ya existe, el sistema continúa sin error

---

## 📂 CASOS DE USO - ESTRUCTURA DE CARPETAS

### CU011: Verificar estructura existente

**Descripción:** El sistema verifica si la estructura de carpetas ya existe antes de crearla.

**Actor:** Sistema

**Precondiciones:**
- El proyecto ha sido registrado

**Flujo Principal:**
1. El sistema genera la ruta base del proyecto
2. El sistema verifica si la carpeta existe
3. El sistema verifica si las subcarpetas existen
4. El sistema retorna el resultado de la verificación

**Flujo Alternativo:**
- **Paso 3:** Si la estructura existe completa, el sistema muestra mensaje y no recrea
- **Paso 3:** Si la estructura existe parcialmente, el sistema solo crea las faltantes

---

### CU012: Descargar estructura en ZIP

**Descripción:** El usuario descarga la estructura completa del proyecto en formato ZIP.

**Actor:** Usuario

**Precondiciones:**
- El proyecto existe y tiene estructura generada

**Flujo Principal:**
1. El usuario navega al proyecto deseado
2. El usuario selecciona la opción "Descargar Estructura"
3. El sistema genera un archivo ZIP de toda la estructura
4. El sistema asigna nombre: `Estructura_[Nombre_Proyecto]_[Fecha].zip`
5. El sistema inicia la descarga
6. El usuario guarda el archivo en su equipo

---

### CU013: Generar archivo README

**Descripción:** El sistema genera un archivo README.md con información del proyecto.

**Actor:** Sistema

**Precondiciones:**
- El proyecto ha sido registrado exitosamente

**Flujo Principal:**
1. El sistema genera el contenido del README
2. Incluye: Nombre del proyecto, descripción, fecha de creación
3. Incluye el listado de la estructura de carpetas
4. El sistema crea el archivo `README.md` en la raíz del proyecto
5. El sistema guarda el archivo

---

### CU014: Confirmar sobrescritura

**Descripción:** El sistema solicita confirmación antes de sobrescribir una estructura existente.

**Actor:** Sistema

**Precondiciones:**
- Se intenta regenerar una estructura que ya existe

**Flujo Principal:**
1. El sistema detecta que la estructura ya existe
2. El sistema muestra un diálogo: "La estructura ya existe. ¿Desea sobrescribirla?"
3. El usuario selecciona "Sobrescribir" o "Cancelar"
4. Si selecciona "Sobrescribir", el sistema regenera la estructura
5. Si selecciona "Cancelar", el sistema cancela la operación

---

## 📊 CASOS DE USO - ALMACENAMIENTO EN EXCEL

### CU015: Guardar empresa en Excel

**Descripción:** El sistema guarda los datos de la empresa en el archivo Excel con formato profesional.

**Actor:** Sistema

**Precondiciones:**
- La empresa ha sido validada exitosamente

**Flujo Principal:**
1. El sistema verifica si el archivo Excel existe
2. Si no existe, el sistema crea el archivo con formato profesional
3. El sistema escribe los datos en la Hoja "Empresa"
4. El sistema aplica formato a las celdas (negritas, colores, bordes)
5. El sistema guarda el archivo
6. El sistema registra la acción en la bitácora

---

### CU016: Guardar proyecto en Excel

**Descripción:** El sistema guarda los datos del proyecto en una hoja nueva del archivo Excel.

**Actor:** Sistema

**Precondiciones:**
- El proyecto ha sido validado exitosamente
- El archivo Excel de la empresa existe

**Flujo Principal:**
1. El sistema abre el archivo Excel de la empresa
2. El sistema crea una hoja nueva con el nombre del proyecto (máx. 31 caracteres)
3. El sistema escribe los datos del proyecto en la hoja
4. El sistema aplica el mismo formato profesional
5. El sistema guarda el archivo
6. El sistema registra la acción en la bitácora

**Flujo Alternativo:**
- **Paso 2:** Si la hoja ya existe, el sistema muestra mensaje de advertencia

---

### CU017: Validar empresa en Excel

**Descripción:** El sistema valida que la empresa seleccionada exista en el archivo Excel.

**Actor:** Sistema

**Precondiciones:**
- El archivo Excel de empresas existe

**Flujo Principal:**
1. El sistema abre el archivo Excel
2. El sistema lee la Hoja "Empresa"
3. El sistema busca el nombre de la empresa
4. El sistema retorna el resultado de la validación

**Flujo Alternativo:**
- **Paso 3:** Si la empresa no existe, el sistema muestra mensaje: "La empresa seleccionada no existe en el registro"

---

### CU018: Generar reporte en Excel

**Descripción:** El sistema genera un reporte con la información de la empresa y sus proyectos.

**Actor:** Usuario

**Precondiciones:**
- Existen empresas y proyectos registrados

**Flujo Principal:**
1. El usuario navega a la sección "Reportes"
2. El usuario selecciona la empresa
3. El usuario hace clic en "Generar Reporte"
4. El sistema consulta el archivo Excel
5. El sistema crea un nuevo archivo Excel
6. El sistema genera la Hoja 1: Resumen de la empresa
7. El sistema genera la Hoja 2: Listado de proyectos
8. El sistema aplica formato profesional
9. El sistema guarda el archivo: `Reporte_General_[Empresa]_[Fecha].xlsx`
10. El sistema inicia la descarga
11. El sistema registra la acción en la bitácora

---

## 📄 CASOS DE USO - PLANTILLAS

### CU019: Copiar plantillas al proyecto

**Descripción:** El sistema copia las plantillas maestras a la carpeta del proyecto.

**Actor:** Sistema

**Precondiciones:**
- La carpeta de plantillas `C:\Grupo Constructor\SiGeVI_Control\Plantillas\` existe
- El proyecto ha sido registrado

**Flujo Principal:**
1. El sistema lee la carpeta de plantillas
2. El sistema identifica los archivos XLSX y PDF
3. Para cada plantilla, el sistema determina su destino
4. Copia plantillas de insumos a `Obras\Lista de Insumos\`
5. Copia plantillas de cronograma a `Obras\Cronograma de Ejercicio de Gasto\`
6. Copia plantillas de reportes a `Reportes\`
7. El sistema registra la acción en la bitácora

**Flujo Alternativo:**
- **Paso 1:** Si la carpeta de plantillas no existe, el sistema la crea vacía
- **Paso 3-6:** Si una plantilla no existe, el sistema registra el error pero continúa

---

### CU020: Proteger plantillas maestras

**Descripción:** El sistema asegura que las plantillas maestras no sean modificadas.

**Actor:** Sistema

**Precondiciones:**
- Las plantillas existen en la carpeta maestra

**Flujo Principal:**
1. El sistema abre la carpeta de plantillas
2. El sistema lee los archivos en modo solo lectura
3. El sistema no permite escritura en la carpeta de plantillas
4. Si se necesita una plantilla, el sistema la copia al proyecto

---

### CU021: Asociar plantilla a carpeta

**Descripción:** El sistema determina a qué carpeta del proyecto debe copiarse cada plantilla.

**Actor:** Sistema

**Precondiciones:**
- Se está copiando una plantilla

**Flujo Principal:**
1. El sistema identifica el tipo de plantilla
2. El sistema determina la carpeta de destino según el tipo
3. Si es plantilla de insumos → `Obras\Lista de Insumos\`
4. Si es plantilla de cronograma → `Obras\Cronograma de Ejercicio de Gasto\`
5. Si es plantilla de reportes → `Reportes\`
6. El sistema realiza la copia en la carpeta determinada

---

## 🎨 CASOS DE USO - EXPERIENCIA DE USUARIO

### CU022: Mostrar feedback en tiempo real

**Descripción:** El sistema muestra indicadores de progreso durante la generación de estructuras.

**Actor:** Sistema

**Precondiciones:**
- Se está ejecutando una operación que requiere tiempo

**Flujo Principal:**
1. El sistema inicia la operación
2. El sistema muestra un indicador de progreso (spinner o barra)
3. El sistema actualiza el progreso en tiempo real
4. El sistema muestra mensajes informativos
5. Al finalizar, el sistema oculta el indicador
6. El sistema muestra un mensaje de confirmación

---

### CU023: Mostrar mensajes de error

**Descripción:** El sistema muestra mensajes de error específicos y accionables.

**Actor:** Sistema

**Precondiciones:**
- Ha ocurrido un error

**Flujo Principal:**
1. El sistema detecta el error
2. El sistema genera un mensaje descriptivo
3. El sistema muestra el mensaje con fondo rojo
4. El sistema incluye una solución sugerida
5. El usuario hace clic en "Cerrar"
6. El sistema cierra el mensaje

---

### CU024: Confirmación visual de acciones

**Descripción:** El sistema usa colores y notificaciones para confirmar acciones.

**Actor:** Sistema

**Precondiciones:**
- Se ha completado una acción

**Flujo Principal:**
1. El sistema completa la acción
2. Para acciones exitosas, muestra fondo verde con ícono de check
3. Para acciones fallidas, muestra fondo rojo con ícono de alerta
4. Para advertencias, muestra fondo amarillo con ícono de exclamación
5. La notificación permanece visible hasta que el usuario la cierra

---

### CU025: Navegación intuitiva

**Descripción:** El usuario navega por el sistema usando un menú claro y consistente.

**Actor:** Usuario

**Precondiciones:**
- El usuario ha iniciado sesión

**Flujo Principal:**
1. El usuario visualiza el menú de navegación
2. El menú muestra las opciones: Inicio, Empresas, Proyectos, Reportes, Bitácora
3. El usuario identifica la página actual por el indicador de menú
4. El usuario hace clic en una opción para navegar
5. El sistema muestra la página seleccionada
6. El usuario puede usar el botón de regreso en cualquier página

---

## 📊 Resumen de Casos de Uso

| Categoría | Cantidad de Casos de Uso |
|-----------|--------------------------|
| Empresas | 5 |
| Proyectos | 5 |
| Estructura de Carpetas | 4 |
| Almacenamiento en Excel | 4 |
| Plantillas | 3 |
| Experiencia de Usuario | 4 |
| **Total** | **25** |

---

## 🔗 Enlaces de Interés

- [Requerimientos del Sistema](./07-REQUERIMIENTOS.md)
- [Estructura de Trabajo](./01-ESTRUCTURA-TRABAJO.md)
- [Flujo de Trabajo](./03-FLUJO-TRABAJO.md)

---

> **📌 Nota:** Este documento describe los casos de uso para la versión 1.0 de SiGeVI. Los casos de uso para versiones futuras se agregarán conforme se definan nuevos requerimientos.

---

**Última actualización:** [Fecha de creación]  
**Versión:** 1.0.0  
**Documento basado en:** Casos de Uso_V3.2

---

[⬅️ Volver al README](./README.md)