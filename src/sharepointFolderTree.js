function sanitizeFolderSegment(value) {
  return String(value || "")
    .trim()
    .replace(/[\\/:*?"<>|]/g, "-")
    .replace(/\s+/g, " ");
}

function buildSharePointFolderTree(project) {
  const projectCode = sanitizeFolderSegment(project.projectCode);
  const projectName = sanitizeFolderSegment(project.projectName);
  const clientName = sanitizeFolderSegment(project.clientName);
  const location = sanitizeFolderSegment(project.location);

  if (!projectCode || !projectName || !clientName || !location) {
    throw new Error("Todos los campos del proyecto son requeridos.");
  }

  const root = projectCode + " - " + projectName;

  return {
    root: root,
    folders: [
      { name: "00_Administrativo", children: ["Contratos", "Permisos", "Facturacion"] },
      { name: "01_Planeacion", children: ["Alcance", "Programa", "Riesgos"] },
      { name: "02_Ejecucion", children: ["Bitacora", "Estimaciones", "Calidad"] },
      { name: "03_Cierre", children: ["Acta_Entrega", "Lecciones_Aprendidas"] },
      { name: "Cliente_" + clientName, children: [] },
      { name: "Ubicacion_" + location, children: [] }
    ]
  };
}

function listSharePointPaths(tree) {
  return tree.folders.reduce(function (paths, folder) {
    var basePath = tree.root + "/" + folder.name;
    paths.push(basePath);

    folder.children.forEach(function (childFolder) {
      paths.push(basePath + "/" + childFolder);
    });

    return paths;
  }, []);
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    buildSharePointFolderTree: buildSharePointFolderTree,
    listSharePointPaths: listSharePointPaths
  };
}

if (typeof window !== "undefined") {
  window.buildSharePointFolderTree = buildSharePointFolderTree;
  window.listSharePointPaths = listSharePointPaths;
}
