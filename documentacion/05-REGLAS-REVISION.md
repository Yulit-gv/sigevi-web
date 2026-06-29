# 🔍 Reglas de Revisión de Código

Este documento establece las políticas y reglas que rigen el proceso de revisión de código en el equipo de desarrollo de **SiGeVI**. El objetivo es garantizar la calidad del código, compartir conocimiento entre los miembros del equipo y mantener un estándar consistente en todo el proyecto.

---

## 🎯 Objetivos de la Revisión

- ✅ Asegurar la calidad del código
- ✅ Detectar errores tempranamente
- ✅ Compartir conocimiento entre el equipo
- ✅ Mantener consistencia en el estilo y arquitectura
- ✅ Mejorar continuamente las habilidades del equipo

---

## 👀 Reglas Generales

| Regla | Descripción |
|-------|-------------|
| **Mínimo de revisores** | 1 |
| **Tiempo máximo de espera** | 24 horas hábiles |
| **Quién puede revisar** | Cualquier miembro del equipo de desarrollo |
| **Aprobación requerida** | Debe ser explícita (no basta con "se ve bien") |
| **PR en borrador** | No requiere revisión hasta que esté marcado como "Listo para revisar" |

---

## 📋 Proceso de Revisión

### 1. Apertura del PR

- El desarrollador abre el Pull Request
- Asigna al menos un revisor
- Vincula el Issue correspondiente (`Closes #000`)
- Completa el checklist del PR

### 2. Revisión

El revisor debe verificar:

- [ ] **Funcionalidad:** ¿El código cumple con los requerimientos?
- [ ] **Calidad:** ¿El código es limpio, legible y mantenible?
- [ ] **Convenciones:** ¿Sigue las convenciones del proyecto?
- [ ] **Errores:** ¿Introduce errores o deuda técnica?
- [ ] **Pruebas:** ¿Se agregaron o actualizaron pruebas?
- [ ] **Documentación:** ¿Se actualizó la documentación si era necesario?

### 3. Comentarios

| Tipo | Descripción | Acción requerida |
|------|-------------|------------------|
| **Bloqueante** | Debe ser corregido antes del merge | ✅ Obligatorio |
| **Sugerencia** | Mejora opcional | Opcional |
| **Pregunta** | Duda que debe ser aclarada | ✅ Responder |
| **Aprobación** | El código está listo para fusionarse | ✅ Obligatorio |

### 4. Aprobación

- El revisor aprueba explícitamente el PR
- Se procede al merge

---

## ⏱️ Tiempos de Espera

| Situación | Tiempo máximo |
|-----------|---------------|
| **Espera de revisor** | 24 horas hábiles |
| **Corrección de comentarios** | 48 horas hábiles |
| **PR sin actividad** | 5 días hábiles (se cierra) |

### ¿Qué hacer si pasa el tiempo?

1. **Sin revisor:** Notificar al equipo en el canal de comunicación
2. **Sin correcciones:** El desarrollador debe notificar que ya está listo
3. **PR inactivo:** Se cierra el PR y se notifica al desarrollador

---

## 🔄 Iteraciones de Revisión

```mermaid
flowchart TD
    A["<b>1. Apertura de PR</b><br/>El desarrollador abre el Pull Request"]
    B["<b>2. Revisión</b><br/>El revisor hace comentarios"]
    C["<b>3. Cambios Solicitados</b><br/>El desarrollador realiza cambios<br/>y sube nuevos commits"]
    D{"<b>4. ¿El revisor<br/>aprueba?</b>"}
    E["<b>5. Merge</b><br/>Se fusiona a 'desarrollo'"]

    A --> B --> C --> D
    D -- "❌ No" --> B
    D -- "✅ Sí" --> E

    classDef inicio    fill:#E3F2FD,stroke:#1565C0,stroke-width:2px,color:#0D47A1;
    classDef proceso   fill:#FFF8E1,stroke:#F9A825,stroke-width:2px,color:#000000;
    classDef decision  fill:#EDE7F6,stroke:#5E35B1,stroke-width:2px,color:#311B92;
    classDef final     fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#1B5E20;

    class A inicio;
    class B,C proceso;
    class D decision;
    class E final;

    linkStyle default stroke:#90A4AE,stroke-width:2px;
```

---

## 📋 Checklist del Revisor

Antes de aprobar un PR, el revisor debe verificar:

### Funcionalidad
- [ ] El código cumple con los criterios de aceptación del Issue
- [ ] No hay funcionalidades rotas

### Calidad del Código
- [ ] El código es legible y está bien estructurado
- [ ] No hay código duplicado innecesario
- [ ] Los nombres de variables y funciones son descriptivos
- [ ] Se siguen los principios SOLID (cuando aplica)

### Estilo y Convenciones
- [ ] Sigue las convenciones de nombramiento
- [ ] El formato del código es consistente
- [ ] No hay acentos ni caracteres especiales

### Pruebas (si aplica)
- [ ] Se agregaron pruebas unitarias o de integración
- [ ] Las pruebas existentes pasan correctamente

### Documentación
- [ ] La documentación fue actualizada si era necesario
- [ ] Los comentarios en el código son claros y útiles

### Seguridad
- [ ] No hay vulnerabilidades conocidas
- [ ] Los datos sensibles no están expuestos

---

## 🚫 Causas de Rechazo

Un PR puede ser rechazado si:

| Causa | Descripción |
|-------|-------------|
| **No cumple con los requerimientos** | El código no resuelve el Issue |
| **Deuda técnica significativa** | Introduce errores o mala práctica |
| **No pasa las pruebas** | Las pruebas fallan |
| **Conflictos no resueltos** | Hay conflictos con `desarrollo` |
| **Documentación no actualizada** | Se requiere documentación pero no se actualizó |
| **Convenciones no seguidas** | No sigue las reglas del proyecto |

---

## 📝 Recomendaciones para el Desarrollador

### Antes de abrir el PR

1. ✅ Asegurarse de que el código funciona correctamente
2. ✅ Ejecutar las pruebas localmente
3. ✅ Actualizar la documentación si es necesario
4. ✅ Revisar el código uno mismo antes de pedir revisión
5. ✅ Asegurarse de que la rama esté actualizada con `desarrollo`

### Durante la Revisión

1. ✅ Responder a todos los comentarios
2. ✅ Realizar los cambios solicitados
3. ✅ Solicitar una nueva revisión después de los cambios
4. ✅ No fusionar sin aprobación

---

## 📝 Recomendaciones para el Revisor

### Buenas Prácticas

1. ✅ Ser respetuoso y constructivo en los comentarios
2. ✅ Explicar el "por qué" detrás de las sugerencias
3. ✅ Enfocarse en el código, no en la persona
4. ✅ Reconocer el buen trabajo
5. ✅ Revisar con suficiente tiempo y atención

### Ejemplos de Comentarios

| ❌ No recomendado | ✅ Recomendado |
|-------------------|----------------|
| "Esto está mal" | "Esta parte podría mejorarse porque [razón]. ¿Qué te parece si lo hacemos así?" |
| "Esto no sirve" | "Sugiero cambiar este enfoque porque [razón]. Podríamos considerar [alternativa]." |
| "No me gusta" | "Prefiero esta opción porque [razón]. ¿Qué opinas?" |

---

## 📊 Resumen Rápido

| Concepto | Regla |
|----------|-------|
| **Revisores mínimos** | 1 |
| **Tiempo de espera** | 24 horas hábiles |
| **Aprobación** | Explícita (no basta con "se ve bien") |
| **Comentarios bloqueantes** | Deben corregirse antes del merge |
| **Sugerencias** | Opcionales |
| **Preguntas** | Deben responderse |
| **PR sin actividad** | Se cierra después de 5 días hábiles |
| **Correcciones** | 48 horas hábiles para realizarlas |

---

## 🔗 Enlaces de Interés

- [Flujo de Trabajo](./03-FLUJO-TRABAJO.md)
- [Convención de Ramas](./02-CONVENCION-RAMAS.md)
- [Ejemplo Práctico](./06-EJEMPLO-PRACTICO.md)

---

> **📌 Nota:** Este documento es de cumplimiento obligatorio. Cualquier duda sobre el proceso de revisión debe ser consultada con el líder técnico del equipo.

---

**Última actualización:** [Fecha de creación]  
**Versión:** 1.0.0

---

[⬅️ Volver al README](./README.md)
