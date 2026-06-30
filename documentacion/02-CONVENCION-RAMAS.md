# 🌿 Convención de Nombres de Ramas

Este documento define los estándares para la nomenclatura de ramas en el repositorio de **SiGeVI**. Seguir estas convenciones garantiza un historial claro, organizado y fácil de rastrear.

Todas las ramas se crean a partir de **Issues de GitHub**, por lo que el nombre de la rama debe estar directamente relacionado con el Issue correspondiente.

---

## 📌 Estructura General

Todas las ramas deben seguir el siguiente formato base:

```
<tipo>/<identificador>-<descripcion-breve>
```

### Componentes:

| Componente | Descripción | Ejemplo |
|------------|-------------|---------|
| **tipo** | Categoría de la tarea (`feat`, `subtask`, `docs`) | `feat` |
| **identificador** | Número de Issue en GitHub | `001` |
| **descripcion-breve** | Descripción corta de la tarea en minúsculas y con guiones | `registro-empresas` |

---

## 🏷️ Tipos de Ramas

### 1. Ramas Principales

| Rama | Propósito | Protegida |
|------|-----------|-----------|
| `main` | Código en producción. Siempre estable. | ✅ Sí |
| `desarrollo` | Rama de integración para el desarrollo activo. | ✅ Sí |

> **⚠️ Importante:** Ningún desarrollador puede hacer push directo a `main` o `desarrollo`. Todo cambio debe llegar mediante Pull Request.

---

### 2. Ramas de Características (Features)

Para el desarrollo de nuevas funcionalidades o tareas principales.

**Formato:**

```
feat/us-<numero-issue>-<descripcion-breve>
```

**Ejemplos:**

```
feat/us-001-registro-empresas
feat/us-002-creacion-proyectos
feat/us-015-generacion-carpetas
feat/us-023-reportes-financieros
```

---

### 3. Ramas de Subtareas

Para tareas más pequeñas que forman parte de una funcionalidad más grande.

**Formato:**

```
subtask-<numero-issue>-<descripcion-breve>
```

**Ejemplos:**

```
subtask-001-formulario-registro
subtask-001-validaciones-rfc
subtask-015-estructura-carpetas
subtask-023-formato-reportes
```

---

### 4. Ramas de Documentación

Para actualizaciones o adiciones a la documentación.

**Formato:**

```
docs/<descripcion-breve>
```

**Ejemplos:**

```
docs/actualizar-readme
docs/convencion-ramas
docs/actualizar-requerimientos
```

---

## 📋 Reglas Generales para Nombres de Ramas

| Regla | Ejemplo |
|-------|---------|
| **Usar minúsculas** | `feat/us-001-registro-empresas` ✅ |
| **Sin acentos** | `creacion-proyectos` ✅ / `creación-proyectos` ❌ |
| **Sin comas** | `registro-empresas` ✅ / `registro,empresas` ❌ |
| **Sin espacios** | `generacion-carpetas` ✅ / `generacion carpetas` ❌ |
| **Usar guiones (-) para separar** | `reportes-financieros` ✅ / `reportes_financieros` ❌ |
| **Sin caracteres especiales** | `feat/us-001` ✅ / `feat/us-001!` ❌ |

---

## 📝 Relación con Issues de GitHub

Cada rama debe estar vinculada a un **Issue de GitHub**. El identificador numérico (`001`, `002`, etc.) debe coincidir con el número del Issue.

### Ejemplo de flujo:

```
Se crea Issue en GitHub: "Registro de Empresas" (#001)
        ↓
Se crea rama: feat/us-001-registro-empresas
        ↓
Se desarrolla y se hacen commits
        ↓
Se abre Pull Request referenciando el Issue (#001)
        ↓
Se hace merge a 'desarrollo'
        ↓
Se cierra el Issue (#001)
```

---

## ✅ Ejemplos de Buenas Prácticas

| ✅ Correcto | ❌ Incorrecto | Razón |
|-------------|---------------|-------|
| `feat/us-001-registro-empresas` | `feature/registro empresas` | No sigue el formato estándar |
| `subtask-003-formulario-registro` | `feat/us-003-subtask-formulario` | Las subtareas no usan `feat/us-` |
| `docs/actualizar-readme` | `docs/actualizar-readme.md` | No incluir extensión de archivo |
| `feat/us-010-validacion-rfc` | `feat/us-010-validación-rfc` | Contiene acento |

---

## 🗑️ Ciclo de Vida de una Rama

1. **Creación:** Desde `desarrollo` (o `main` en casos especiales)
2. **Desarrollo:** Commits regulares con mensajes claros
3. **Push:** Subir cambios a la rama remota
4. **Pull Request:** Abrir PR hacia `desarrollo`
5. **Revisión:** Al menos un revisor debe aprobar
6. **Merge:** Fusionar cambios a `desarrollo`
7. **Eliminación:** Eliminar la rama después del merge exitoso
8. **Cierre:** Cerrar el Issue en GitHub

---

> **📌 Nota:** Este documento es de cumplimiento obligatorio. Cualquier desviación debe ser justificada y aprobada por el líder técnico del equipo.

---

**Última actualización:** [Fecha de creación]  
**Versión:** 1.0.0

---

[⬅️ Volver al README](./README.md)
