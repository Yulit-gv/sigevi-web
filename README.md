# SiGeVi_Web

Plataforma web base para el control y supervisión de proyectos de construcción en México.

## Objetivo inicial

Este repositorio inicia con una arquitectura simple y extensible para que 3 colaboradores (2 desarrolladores + líder del proyecto) puedan evolucionar el sistema por fases.

La primera funcionalidad implementada permite:
- capturar datos básicos del proyecto desde la interfaz web,
- generar automáticamente un árbol de carpetas estándar para SharePoint,
- visualizar rutas sugeridas y un payload JSON base para su futura integración con Microsoft Graph/SharePoint API.

## Estructura base

```text
.
├── index.html
├── styles.css
├── src
│   ├── app.js
│   └── sharepointFolderTree.js
└── tests
    └── sharepointFolderTree.test.js
```

## Ejecución local

1. Abrir `index.html` en el navegador.
2. Capturar la información del proyecto.
3. Presionar **Generar árbol para SharePoint**.

## Pruebas

Ejecutar:

```bash
node --test /home/runner/work/SiGeVi_Web/SiGeVi_Web/tests/sharepointFolderTree.test.js
```
