# 🏗️ Estructura de Trabajo

Este documento describe la visión general del flujo de trabajo del equipo de desarrollo de **SiGeVI**. Está diseñado para que cualquier persona nueva entienda rápidamente cómo operamos, cuáles son nuestros objetivos y cómo se organiza el trabajo.

---

## 🎯 Objetivo del Proyecto

**SiGeVI (Sistema de Gestión y Visualización Interno)** es una plataforma interna desarrollada para automatizar y optimizar los procesos administrativos en el sector de la construcción.

### Alcance Inicial (Fase 1)

- Generación automatizada de estructuras de carpetas en Windows
- Manejo de documentos y plantillas (XLSX, PDF)
- Registro de Empresas y Proyectos
- Generación de reportes financieros en Excel

### Visión a Futuro

- Integración con bases de datos SQL
- Automatización financiera
- Control de inventario en tiempo real

---

## 🧱 Stack Tecnológico

| Capa | Tecnología | Propósito |
|------|------------|-----------|
| **Frontend** | HTML5, CSS, JavaScript | Interfaz de usuario, validaciones en tiempo real, experiencia responsiva |
| **Backend** | Python | Lógica del servidor, manipulación de archivos, automatización ofimática |
| **Base de Datos (Fase 1)** | Excel (XLSX) | Persistencia de datos a través de Python (openpyxl, pandas) |
| **Base de Datos (Futuro)** | SQL | Integridad referencial y escalabilidad |

---

## 👥 Roles del Equipo

| Rol | Nombre | Responsabilidad |
|-----|--------|-----------------|
| **Líder de Proyecto Técnico** | Yulit | Supervisión técnica, garantizar la calidad del código, coordinar al equipo de desarrollo. |
| **Desarrollador de Software** | Arturo | Implementación del código, creación de funcionalidades, mantenimiento del repositorio y documentación. |
| **Analista de Sistemas** | Enrique | **Toma de decisiones técnicas y funcionales.** Guía y orienta al equipo sobre lo que se espera en el desarrollo y en el proceso. Define requerimientos y casos de uso. |
| **Product Owner** | Natalia | Define la visión del proyecto, prioriza el backlog y asegura que el desarrollo cumpla con los procesos contables y administrativos esperados. |

---

## 🌿 Flujo de Trabajo General

Nuestro flujo de trabajo se basa en **Git Flow** adaptado a las necesidades del equipo. El ciclo de vida de una tarea es el siguiente:

```mermaid
flowchart TD
    A[1. Creación de Issue en GitHub] --> B["2. Creación de rama desde 'desarrollo'<br/>(feat/us-000-nombre-tarea o subtask-000-nombre)"]
    B --> C["3. Desarrollo y commits<br/>(mensajes claros y descriptivos)"]
    C --> D[4. Push a la rama remota]
    D --> E["5. Apertura de Pull Request (PR) hacia 'desarrollo'"]
    E --> F[6. Revisión de código mínimo 1 revisor]
    F --> G[7. Aprobación del PR]
    G --> H["8. Merge a 'desarrollo'"]
    H --> I[9. Eliminación de la rama]
    I --> J[10. Cierre de Issue en GitHub]

    classDef inicio fill:#D6EAF8,stroke:#2980B9,stroke-width:2px,color:#000;
    classDef desarrollo fill:#D5F5E3,stroke:#27AE60,stroke-width:2px,color:#000;
    classDef revision fill:#FCF3CF,stroke:#F1C40F,stroke-width:2px,color:#000;
    classDef cierre fill:#FADBD8,stroke:#E74C3C,stroke-width:2px,color:#000;

    class A inicio;
    class B,C,D desarrollo;
    class E,F,G revision;
    class H,I,J cierre;
```

### Ramas Principales

| Rama | Propósito | Protegida |
|------|-----------|-----------|
| `main` | Código en producción. Siempre estable. | ✅ Sí |
| `desarrollo` | Rama de integración para el desarrollo activo. | ✅ Sí |

> **⚠️ Importante:** Ningún desarrollador puede hacer push directo a `main` o `desarrollo`. Todo cambio debe llegar mediante Pull Request.

---

## 🏷️ Tipos de Ramas

Todas las ramas se crean a partir de **Issues de GitHub**. El nombre de la rama dependerá del tipo de Issue:

| Tipo | Propósito | Formato |
|------|-----------|---------|
| **Feature** | Nueva funcionalidad o tarea principal | `feat/us-000-nombre-de-la-tarea` |
| **Subtarea** | Parte de una funcionalidad más grande | `subtask-000-nombre-de-la-subtarea` |
| **Documentación** | Actualización de documentación | `docs/descripcion-breve` |

> **📌 Reglas para nombres de ramas:**
> - Usar **minúsculas**
> - **Sin comas** (`,`) ni **acentos** (á, é, í, ó, ú)
> - Usar **guiones** (`-`) para separar palabras
> - El número `000` corresponde al número de Issue en GitHub

**Ejemplos:**

**Correctos:**
- ✅ `feat/us-001-registro-empresas`
- ✅ `feat/us-002-creacion-proyectos`
- ✅ `subtask-003-formulario-registro`
- ✅ `subtask-004-validaciones-rfc`
- ✅ `docs/actualizar-readme`

**Incorrectos:**
- ❌ `feat/us-001/Registro Empresas` (contiene espacios y mayúsculas)
- ❌ `feat/us-002-creación-proyectos` (contiene acento)
- ❌ `subtask-003,formulario` (contiene coma)


---

## 📝 Políticas de Commits

- **Mensajes claros y descriptivos** en español
- **Formato sugerido:** `<tipo>: <descripción breve>`
- Ejemplos:
  - `feat: agregar formulario registro de empresas`
  - `fix: corregir validación de RFC`
  - `docs: actualizar convención de ramas`

---

## 🔍 Revisión de Código

- **Mínimo 1 revisor** por Pull Request
- **Tiempo máximo de espera:** 24 horas hábiles
- **Criterios de aprobación:**
  - El código cumple con los requerimientos
  - No introduce errores o deuda técnica
  - Sigue las convenciones del proyecto

---

## 📂 Estructura del Repositorio (Pendiente)

La estructura detallada de carpetas del proyecto se encuentra en el archivo:

➡️ [04-ESTRUCTURA-CARPETAS.md](./04-ESTRUCTURA-CARPETAS.md)

> **Nota:** Este documento está siendo definido por la compañera encargada de la arquitectura del proyecto.

---

## 🔗 Enlaces de Interés

- [Requerimientos del Proyecto](./07-REQUERIMIENTOS.md)
- [Casos de Uso](./08-CASOS-USO.md)
- [Convención de Ramas](./02-CONVENCION-RAMAS.md)
- [Flujo de Trabajo Detallado](./03-FLUJO-TRABAJO.md)

---

> **📌 Nota:** Este documento es una guía general. Para detalles específicos sobre cada tema, consulta los archivos correspondientes dentro de esta documentación.

---

**Última actualización:** [Fecha de creación]  
**Versión:** 1.0.0

---

[⬅️ Volver al README](./README.md)

