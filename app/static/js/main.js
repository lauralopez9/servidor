document.addEventListener("DOMContentLoaded", () => {
  const sidebar = document.querySelector(".sidebar");
  const sidebarToggle = document.querySelector("#sidebarToggle");
  const loader = document.querySelector("#pageLoader");

  if (sidebarToggle && sidebar) {
    sidebarToggle.addEventListener("click", () => {
      sidebar.classList.toggle("show");
    });
  }

  document.querySelectorAll(".delete-form").forEach((form) => {
    form.addEventListener("submit", (event) => {
      const confirmed = window.confirm("Deseas eliminar este registro?");
      if (!confirmed) {
        event.preventDefault();
      }
    });
  });

  document.querySelectorAll("form").forEach((form) => {
    form.addEventListener("submit", () => {
      if (loader && !form.classList.contains("delete-form")) {
        loader.classList.remove("d-none");
      }
    });
  });
});
