const sanitizeFolderSegment = (value) => {
  return String(value || "")
    .trim()
    .replace(/[\\/:*?"<>|]/g, "-")
    .replace(/\s+/g, " ");
};

const buildSharePointFolderTree = (project) => {
  const projectCode = sanitizeFolderSegment(project.projectCode);
  const projectName = sanitizeFolderSegment(project.projectName);
  const clientName = sanitizeFolderSegment(project.clientName);
  const location = sanitizeFolderSegment(project.location);

  if (!projectCode || !projectName || !clientName || !location) {
    throw new Error("Todos los campos del proyecto son requeridos.");
  }

  const root = `${projectCode} - ${projectName}`;

  return {
    root: root,
    folders: [
      { name: "00_Administrativo", children: ["Contratos", "Permisos", "Facturación"] },
      { name: "01_Planeación", children: ["Alcance", "Programa", "Riesgos"] },
      { name: "02_Ejecución", children: ["Bitácora", "Estimaciones", "Calidad"] },
      { name: "03_Cierre", children: ["Acta_Entrega", "Lecciones_Aprendidas"] },
      { name: `Cliente_${clientName}`, children: [] },
      { name: `Ubicación_${location}`, children: [] }
    ]
  };
};

const listSharePointPaths = (tree) => {
  return tree.folders.reduce((paths, folder) => {
    const basePath = `${tree.root}/${folder.name}`;
    paths.push(basePath);

    folder.children.forEach((childFolder) => {
      paths.push(`${basePath}/${childFolder}`);
    });

    return paths;
  }, []);
};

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
