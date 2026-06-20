(function () {
  const form = document.getElementById("project-form");
  const result = document.getElementById("result");
  const pathsList = document.getElementById("paths-list");
  const jsonOutput = document.getElementById("json-output");
  const errorMessage = document.getElementById("error-message");

  form.addEventListener("submit", function (event) {
    event.preventDefault();

    const formData = new FormData(form);
    const project = {
      projectCode: formData.get("projectCode"),
      projectName: formData.get("projectName"),
      clientName: formData.get("clientName"),
      location: formData.get("location")
    };

    errorMessage.textContent = "";
    errorMessage.classList.add("hidden");
    result.classList.add("hidden");

    let tree;
    try {
      tree = window.buildSharePointFolderTree(project);
    } catch (error) {
      errorMessage.textContent = error.message;
      errorMessage.classList.remove("hidden");
      return;
    }

    const paths = window.listSharePointPaths(tree);

    pathsList.innerHTML = "";
    paths.forEach(function (path) {
      const item = document.createElement("li");
      item.textContent = path;
      pathsList.appendChild(item);
    });

    jsonOutput.textContent = JSON.stringify(tree, null, 2);
    result.classList.remove("hidden");
  });
})();
