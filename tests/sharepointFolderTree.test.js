const test = require("node:test");
const assert = require("node:assert/strict");

const {
  buildSharePointFolderTree,
  listSharePointPaths
} = require("../src/sharepointFolderTree");

test("genera árbol base de carpetas para SharePoint", () => {
  const tree = buildSharePointFolderTree({
    projectCode: "MX-001",
    projectName: "Torre Centro",
    clientName: "Cliente Demo",
    location: "CDMX"
  });

  assert.equal(tree.root, "MX-001 - Torre Centro");
  assert.equal(tree.folders[0].name, "00_Administrativo");
  assert.equal(tree.folders[4].name, "Cliente_Cliente Demo");
  assert.equal(tree.folders[5].name, "Ubicación_CDMX");
});

test("lista rutas completas para creación en SharePoint", () => {
  const tree = buildSharePointFolderTree({
    projectCode: "MX-002",
    projectName: "Plaza Norte",
    clientName: "Cliente Uno",
    location: "Monterrey"
  });

  const paths = listSharePointPaths(tree);

  assert.ok(paths.includes("MX-002 - Plaza Norte/00_Administrativo/Contratos"));
  assert.ok(paths.includes("MX-002 - Plaza Norte/03_Cierre/Acta_Entrega"));
  assert.ok(paths.includes("MX-002 - Plaza Norte/Ubicación_Monterrey"));
});

test("falla cuando faltan campos requeridos", () => {
  assert.throws(
    () => buildSharePointFolderTree({ projectCode: "MX-003", projectName: "", clientName: "A", location: "B" }),
    /requeridos/
  );
});
