(function () {
  var form = document.getElementById("project-form");
  var result = document.getElementById("result");
  var pathsList = document.getElementById("paths-list");
  var jsonOutput = document.getElementById("json-output");

  form.addEventListener("submit", function (event) {
    event.preventDefault();

    var formData = new FormData(form);
    var project = {
      projectCode: formData.get("projectCode"),
      projectName: formData.get("projectName"),
      clientName: formData.get("clientName"),
      location: formData.get("location")
    };

    var tree;
    try {
      tree = window.buildSharePointFolderTree(project);
    } catch (error) {
      alert(error.message);
      return;
    }

    var paths = window.listSharePointPaths(tree);

    pathsList.innerHTML = "";
    paths.forEach(function (path) {
      var item = document.createElement("li");
      item.textContent = path;
      pathsList.appendChild(item);
    });

    jsonOutput.textContent = JSON.stringify(tree, null, 2);
    result.classList.remove("hidden");
  });
})();
