# 🎯 Ejemplo Práctico de Flujo de Trabajo

Este documento presenta un ejemplo paso a paso del flujo de trabajo completo de **SiGeVI**, desde la creación del Issue hasta el cierre de la tarea. El ejemplo utilizará una funcionalidad real del proyecto para ilustrar todo el proceso.

---

## 📌 Funcionalidad de Ejemplo

**Tarea:** Registro de Empresas en el sistema

**Descripción:** Crear la funcionalidad que permita registrar nuevas empresas en SiGeVI, incluyendo validación de RFC, captura de datos básicos y almacenamiento en Excel.

---

## 🔢 Número de Ejemplo

Para este caso práctico, utilizaremos el **Issue #001**.

---

## 👥 Roles del Ejemplo

| Rol | Persona | Responsabilidad |
|-----|---------|-----------------|
| **Analista de Sistemas** | Enrique | Crea el Issue y la rama `feat/us-...` con destino a `desarrollo` |
| **Desarrollador** | Arturo | Realiza el desarrollo, commits, push y abre el PR |
| **Revisora** | Yulit | Revisa, aprueba y autoriza el merge |

---

## 📋 PASO 1: Creación del Issue

**Quién lo crea:** Analista de Sistemas (Enrique)

### Contenido del Issue:

```markdown
## 📌 Título
Registro de Empresas

## 📋 Descripción
Crear la funcionalidad que permita registrar nuevas empresas en el sistema.

### Datos a capturar:
- Razón Social
- RFC (validar formato: 12 o 13 caracteres)
- Dirección
- Teléfono
- Correo electrónico

### Validaciones:
- RFC: 12 caracteres (Persona Moral) o 13 caracteres (Persona Física)
- Teléfono: formato válido (10 dígitos)
- Correo: formato de correo válido

### Almacenamiento:
- Guardar en archivo Excel (Empresas.xlsx)

## ✅ Criterios de Aceptación
- [ ] El formulario muestra todos los campos requeridos
- [ ] La validación de RFC funciona correctamente
- [ ] Los datos se guardan en el archivo Excel
- [ ] Se muestra mensaje de éxito al guardar
- [ ] Se muestra mensaje de error si hay validaciones fallidas

## 📎 Etiquetas
- `feature`
- `frontend`
- `backend`

## 👤 Asignado a
@Arturo (Desarrollador de Software)
```

---

## 🌿 PASO 2: Creación de la Rama

**Quién:** Analista de Sistemas (Enrique)

A partir del Issue creado, Enrique genera la rama de trabajo con destino a `desarrollo`.

```bash
# 1. Cambiar a desarrollo y actualizar
git checkout desarrollo
git pull origin desarrollo

# 2. Crear la rama desde desarrollo
git checkout -b feat/us-001-registro-empresas

# 3. Subir la rama al repositorio remoto
git push origin feat/us-001-registro-empresas
```

**Resultado:**

- Rama creada: `feat/us-001-registro-empresas` (con destino a `desarrollo`)
- Issue #001 vinculado y asignado a **Arturo**

---

## 💻 PASO 3: Desarrollo y Commits

**Quién:** Desarrollador (Arturo)

Con la tarea asignada, Arturo se cambia a la rama localmente y la actualiza con lo último de `desarrollo` antes de trabajar.

### Preparación de la rama:

```bash
# 1. Traer las ramas remotas
git fetch origin

# 2. Cambiarse a la rama de trabajo localmente
git checkout feat/us-001-registro-empresas

# 3. Actualizar la rama con lo último de desarrollo (merge)
git merge origin/desarrollo
```

### Commits realizados:

```bash
# Commit 1: Estructura del formulario
git add .
git commit -m "feat: agregar estructura HTML del formulario de registro de empresas"

# Commit 2: Estilos CSS
git add .
git commit -m "style: agregar estilos para formulario de registro"

# Commit 3: Validaciones en Frontend
git add .
git commit -m "feat: agregar validaciones de RFC y campos en JavaScript"

# Commit 4: Lógica Backend en Python
git add .
git commit -m "feat: agregar endpoint para registrar empresas en Excel"

# Commit 5: Corrección de validación de RFC
git add .
git commit -m "fix: corregir validación de RFC para personas físicas y morales"
```

### Subir los cambios (push desde VSC):

```bash
# Subir commits a la rama remota
git push origin feat/us-001-registro-empresas
```

---

## 🔀 PASO 4: Apertura del Pull Request

**Quién:** Desarrollador (Arturo)

### Acciones:

1. Abrir GitHub; aparece el botón para crear el **Pull Request** de la rama recién subida
2. Asegurarse de que el PR vaya con destino a `desarrollo`: `feat/us-001-registro-empresas` → `desarrollo`
3. Completar la plantilla del PR con el trabajo realizado en la rama
4. Asignar al revisor (**Yulit**) e indicar el **sprint** al que pertenece

### Contenido del PR:

```markdown
## 📌 Descripción
Se implementa el formulario de registro de empresas con validaciones y almacenamiento en Excel.

### Cambios realizados:
- Formulario HTML con todos los campos requeridos
- Estilos CSS responsivos
- Validaciones JavaScript en Frontend
- Endpoint Python para guardar en Excel
- Pruebas de validación de RFC

## 🔗 Issue Relacionado
Closes #001

## 🧪 Pruebas Realizadas
- [x] Validación de RFC (12 y 13 caracteres)
- [x] Validación de teléfono (10 dígitos)
- [x] Validación de correo electrónico
- [x] Guardado correcto en Excel
- [x] Mensajes de éxito y error

## 📋 Checklist
- [x] El código sigue las convenciones del proyecto
- [x] Se agregaron pruebas si era necesario
- [x] La documentación fue actualizada
- [x] El código no introduce deuda técnica

## 👀 Revisores
@Yulit

## 🏃 Sprint
Sprint correspondiente
```

---

## 👀 PASO 5: Revisión de Código

**Quién:** Revisora (Yulit)

### Comentarios realizados:

> ✅ **Aprobación:** El código cumple con los requerimientos y sigue las convenciones del proyecto.
>
> **Sugerencia:** Podríamos agregar validación adicional para el campo de correo electrónico para evitar dominios no válidos.
>
> **Pregunta:** ¿Se consideró el caso de RFC duplicado en el Excel?

### Correcciones del desarrollador (Arturo):

```bash
# Responder comentarios y realizar cambios
git add .
git commit -m "fix: agregar validación de correo y duplicidad de RFC"
git push origin feat/us-001-registro-empresas
```

### Aprobación final:

> ✅ **Aprobación:** Todo está correcto. ¡Buen trabajo!

---

## 🔀 PASO 6: Merge a Desarrollo

**Quién:** Revisora (Yulit) / Desarrollador (Arturo)

### Acciones en GitHub:

1. Verificar que el PR está aprobado
2. Hacer clic en **"Squash and merge"**
3. Confirmar el merge

**Resultado:**

- Los cambios se integran a `desarrollo`
- El Issue #001 se cierra automáticamente
- Se muestra el botón **"Delete branch"** en GitHub

---

## 🗑️ PASO 7: Eliminación de la Rama

**Quién:** Desarrollador (Arturo)

### Acciones en GitHub:

1. Hacer clic en **"Delete branch"** para eliminar la rama remota
2. Confirmar la eliminación

### Acciones en VSC (buena práctica):

```bash
# Cambiarse a desarrollo y actualizar
git checkout desarrollo
git pull origin desarrollo

# Eliminar la rama local
git branch -d feat/us-001-registro-empresas

# Sincronizar referencias remotas eliminadas
git fetch --prune
```

---

## ✅ PASO 8: Cierre del Issue

**Quién:** Automático

**Resultado:**

- El Issue #001 se cierra automáticamente al hacer merge del PR
- Queda registrado en el historial como **"Cerrado"**
- La tarea se marca como **"Completada"**

---

## 📊 Resumen del Flujo Completo

| Paso | Acción | ¿Quién? | Tiempo estimado |
|------|--------|---------|-----------------|
| 1 | Crear Issue | Analista (Enrique) | 15-30 min |
| 2 | Crear rama (destino `desarrollo`) | Analista (Enrique) | 5 min |
| 3 | Cambiarse a la rama y actualizar con `desarrollo` | Desarrollador (Arturo) | 5 min |
| 4 | Desarrollar y commitear | Desarrollador (Arturo) | 2-4 horas |
| 5 | Push a remoto | Desarrollador (Arturo) | 2 min |
| 6 | Abrir PR (asignar revisor y sprint) | Desarrollador (Arturo) | 5 min |
| 7 | Revisar código | Revisora (Yulit) | 30-60 min |
| 8 | Aprobar | Revisora (Yulit) | 2 min |
| 9 | Squash and merge (desde GitHub) | Yulit / Arturo | 2 min |
| 10 | Eliminar rama (remota y local) | Desarrollador (Arturo) | 2 min |
| 11 | Cierre de Issue (automático) | Automático | - |

---

## 🔗 Enlaces de Interés

- [Flujo de Trabajo Detallado](./03-FLUJO-TRABAJO.md)
- [Convención de Ramas](./02-CONVENCION-RAMAS.md)
- [Reglas de Revisión](./04-REGLAS-REVISION.md)

---

> **📌 Nota:** Este ejemplo es ilustrativo. El flujo real puede variar según la complejidad de la tarea y las necesidades específicas del proyecto.

---

**Última actualización:** [Fecha de creación]  
**Versión:** 1.0.0

---

[⬅️ Volver al README](./README.md)
