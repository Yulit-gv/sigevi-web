# 🔄 Flujo de Trabajo

Este documento describe de manera detallada el flujo de trabajo que debe seguir todo el equipo de desarrollo de **SiGeVI** para la creación, desarrollo, revisión y fusión de código. El objetivo es garantizar un proceso ordenado, eficiente y con la calidad necesaria para el proyecto.

---

## 📋 Ciclo de Vida de una Tarea

El siguiente diagrama muestra el ciclo de vida completo de una tarea, desde su creación hasta su cierre:

```mermaid
flowchart TD
    A["<b>1. Creación de Issue</b><br/>Se crea un Issue en GitHub<br/>describiendo la tarea"]
    B["<b>2. Creación de Rama</b><br/>Se crea la rama desde 'desarrollo'<br/>feat/us-000-nombre o subtask-000-nombre"]
    C["<b>3. Desarrollo y Commits</b><br/>Commits con mensajes claros<br/>y descriptivos"]
    D["<b>4. Push</b><br/>Se suben los cambios<br/>a la rama remota"]
    E["<b>5. Apertura de PR</b><br/>Pull Request hacia 'desarrollo'<br/>vinculando el Issue"]
    F["<b>6. Revisión de Código</b><br/>Mínimo 1 revisor aprueba<br/>Máx. 24 horas hábiles"]
    G["<b>7. Aprobación</b><br/>El PR es aprobado<br/>desde GitHub"]
    H["<b>8. Merge</b><br/>Se fusiona la rama a<br/>'desarrollo' desde GitHub"]
    I["<b>9. Eliminar Rama</b><br/>GitHub muestra 'Delete branch'<br/>Se borra remota (y opcional local)"]
    J["<b>10. Cierre de Issue</b><br/>Se cierra automáticamente y queda<br/>en el historial como 'completado'"]

    A --> B --> C --> D --> E --> F --> G --> H --> I --> J

    classDef inicio      fill:#E3F2FD,stroke:#1565C0,stroke-width:2px,color:#0D47A1;
    classDef desarrollo  fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#1B5E20;
    classDef revision    fill:#FFF8E1,stroke:#F9A825,stroke-width:2px,color:#000000;
    classDef cierre      fill:#FCE4EC,stroke:#C2185B,stroke-width:2px,color:#000000;

    class A inicio;
    class B,C,D desarrollo;
    class E,F,G revision;
    class H,I,J cierre;

    linkStyle default stroke:#90A4AE,stroke-width:2px;
```

---

## 📝 Creación de Issues

### ¿Cuándo se crea un Issue?

- Cuando se identifica una nueva funcionalidad o mejora
- Cuando se detecta un error en desarrollo o pruebas
- Cuando se necesita actualizar documentación

### Estructura del Issue

Un Issue debe contener al menos:

```markdown
## 📌 Título
Descripción breve de la tarea

## 📋 Descripción
Explicación detallada de lo que se necesita hacer

## ✅ Criterios de Aceptación
- [ ] Criterio 1
- [ ] Criterio 2
- [ ] Criterio 3

## 📎 Etiquetas
- `feature`, `bug`, `docs`, `subtask`, etc.
```

---

## 🌿 Creación de Ramas

### ¿Cuándo se crea una rama?

- Inmediatamente después de que un Issue sea asignado a un desarrollador
- La rama siempre debe crearse desde `desarrollo` (excepto casos especiales)

### Comandos para crear una rama en VSC

```bash
# Cambiar a la rama desarrollo y actualizarla
git checkout desarrollo
git pull origin desarrollo

# Crear nueva rama
git checkout -b feat/us-001-nombre-tarea

# Subir la rama al repositorio remoto
git push origin feat/us-001-nombre-tarea
```

---

## 📝 Políticas de Commits

### Formato

```
<tipo>: <descripción breve>
```

### Tipos de Commits

| Tipo | Propósito |
|------|-----------|
| `feat` | Nueva funcionalidad |
| `fix` | Corrección de errores |
| `docs` | Cambios en documentación |
| `style` | Cambios de formato (espacios, comas, etc.) |
| `refactor` | Refactorización de código |
| `test` | Agregar o modificar pruebas |
| `chore` | Cambios en configuración o tareas de mantenimiento |

### Ejemplos

```
feat: agregar formulario registro de empresas
fix: corregir validación de RFC
docs: actualizar convención de ramas
refactor: optimizar función de generación de carpetas
test: agregar pruebas para validación de formularios
```

### Recomendaciones

- Usar imperativo en los mensajes (ej: "agregar", no "agregué")
- Máximo 50 caracteres en el asunto
- Si es necesario, agregar un cuerpo con más detalles después de una línea en blanco

---

## 🔀 Pull Requests (PR)

### ¿Cuándo se abre un PR?

- Cuando la tarea está completa y lista para revisión
- Cuando se quiere solicitar feedback sobre el trabajo en progreso (PR en borrador)

### Estructura del PR

```markdown
## 📌 Descripción
Explicación de los cambios realizados

## 🔗 Issue Relacionado
Closes #000

## 🧪 Pruebas Realizadas
- [ ] Prueba 1
- [ ] Prueba 2

## 📋 Checklist
- [ ] El código sigue las convenciones del proyecto
- [ ] Se agregaron pruebas si era necesario
- [ ] La documentación fue actualizada
- [ ] El código no introduce deuda técnica

## 👀 Revisores
@usuario
```

### Proceso de Apertura

1. Asegurarse de que la rama esté actualizada con `desarrollo`
2. Abrir el PR en GitHub
3. Asignar al menos un revisor
4. Vincular el Issue correspondiente (`Closes #000`)

---

## 👀 Revisión de Código

### Reglas de Revisión

| Regla | Descripción |
|-------|-------------|
| **Mínimo de revisores** | 1 |
| **Tiempo máximo de espera** | 24 horas hábiles |
| **Quién puede revisar** | Cualquier miembro del equipo |
| **Aprobación** | Debe ser explícita (no basta con "se ve bien") |

### Criterios de Aprobación

- ✅ El código cumple con los requerimientos del Issue
- ✅ Sigue las convenciones del proyecto
- ✅ No introduce errores o deuda técnica
- ✅ Las pruebas (si aplican) son correctas
- ✅ La documentación fue actualizada si era necesario

### Tipos de Comentarios

| Tipo | Descripción |
|------|-------------|
| **Bloqueante** | Debe ser corregido antes del merge |
| **Sugerencia** | Mejora opcional, no bloquea el merge |
| **Pregunta** | Duda que debe ser aclarada |
| **Aprobación** | El código está listo para fusionarse |

---

## 🔀 Merge a Desarrollo

> **📌 Importante:** El proceso recomendado es realizar el **merge directamente desde la plataforma de GitHub**. Una vez que el PR ha sido **aprobado**, GitHub habilita el botón **"Merge pull request"**. Al confirmarlo, los cambios se integran a `desarrollo` automáticamente, sin necesidad de hacer el merge manual desde la terminal.

### Condiciones para el Merge

- ✅ El PR ha sido aprobado por al menos 1 revisor
- ✅ No hay conflictos con `desarrollo`
- ✅ La rama está actualizada con `desarrollo`
- ✅ Todos los comentarios bloqueantes han sido resueltos

### Tipos de Merge

| Tipo | Cuándo usarlo |
|------|---------------|
| **Merge Commit** | Tareas normales con múltiples commits |
| **Squash and Merge** | Tareas pequeñas con commits intermedios no relevantes |
| **Rebase and Merge** | Para mantener un historial lineal (menos común) |

> **Recomendación:** Usar **Merge Commit** para mantener el historial de trabajo, o **Squash and Merge** para tareas pequeñas.

### Merge desde la terminal de VSC(alternativa)

Si por alguna razón se necesita hacer el merge de forma manual (no recomendado si se trabaja con PRs en GitHub):

```bash
# Cambiar a desarrollo
git checkout desarrollo

# Actualizar desarrollo
git pull origin desarrollo

# Fusionar la rama
git merge --no-ff feat/us-001-nombre-tarea

# Subir cambios
git push origin desarrollo
```

---

## 🗑️ Eliminación de Ramas

> **📌 Aclaración del flujo real:** Después de hacer **push**, el código se **revisa** mediante el Pull Request. Si el PR es **aprobado**, el **merge se realiza desde la plataforma de GitHub**. Justo después del merge, **GitHub muestra automáticamente el botón "Delete branch"**, con el cual eliminas la **rama remota**. Opcionalmente, también puedes eliminar la **copia local** desde tu equipo.

### ¿Cuándo se eliminan?

- Inmediatamente después del merge exitoso
- La eliminación remota se hace con el botón **"Delete branch"** de GitHub
- La eliminación local es opcional y se hace desde la terminal

### Eliminación de la rama en la terminal de VSC

```bash
# Eliminar la rama local (opcional, en tu equipo)
git branch -d feat/us-001-nombre-tarea

# Sincronizar referencias remotas ya eliminadas en GitHub
git fetch --prune

# (Solo si NO usaste el botón de GitHub) Eliminar la rama remota manualmente
git push origin --delete feat/us-001-nombre-tarea
```

### ¿Por qué eliminar?

- Mantener el repositorio limpio y organizado
- Evitar confusiones con ramas obsoletas
- Facilitar la navegación

> **⚠️ Nota sobre el Issue:** El **Issue NO se elimina**. Al hacer merge de un PR vinculado con `Closes #000`, el Issue se **cierra automáticamente** y **queda registrado en el historial del repositorio como "completado / cerrado"**, conservando toda su trazabilidad.

---

## 📋 Resumen Rápido

| Paso | Acción | ¿Quién? |
|------|--------|---------|
| 1 | Crear Issue | Analista / Product Owner |
| 2 | Crear rama | Desarrollador |
| 3 | Desarrollar y commitear | Desarrollador |
| 4 | Push a remoto | Desarrollador |
| 5 | Abrir PR | Desarrollador |
| 6 | Revisar código | Revisor (mínimo 1) |
| 7 | Aprobar | Revisor |
| 8 | Merge a desarrollo (desde GitHub) | Desarrollador |
| 9 | Eliminar rama (botón de GitHub + local) | Desarrollador |
| 10 | Cierre de Issue (automático, queda en historial) | Automático / Desarrollador |

---

## 🔗 Enlaces de Interés

- [Convención de Ramas](./convencion-ramas.md)
- [Reglas de Revisión](./reglas-revision.md)
- [Ejemplo Práctico](./ejemplo-practico.md)

> **📌 Nota:** Este documento es de cumplimiento obligatorio. Cualquier duda sobre el proceso debe ser consultada con el líder técnico del equipo.

---

**Última actualización:** [Fecha de creación]  
**Versión:** 1.0.0

---

[⬅️ Volver al README](./README.md)
