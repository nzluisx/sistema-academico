const form = document.querySelector("#studentForm");
const rows = document.querySelector("#studentRows");
const search = document.querySelector("#search");
const message = document.querySelector("#message");
const fields = ["codigo", "nombres", "apellidos", "correo", "carrera", "semestre"];

function showMessage(text, type = "danger") {
  message.className = `alert alert-${type}`;
  message.textContent = text;
}

async function loadStudents() {
  const response = await fetch(`/api/students?search=${encodeURIComponent(search.value)}`);
  const students = await response.json();
  rows.innerHTML = students.map((student) => `
    <tr>
      <td>${student.codigo}</td>
      <td>${student.apellidos}, ${student.nombres}</td>
      <td>${student.correo}</td>
      <td>${student.carrera}</td>
      <td>${student.semestre}</td>
      <td class="text-nowrap">
        <button class="action-button text-primary" data-action="edit" data-id="${student.id}" title="Editar">Editar</button>
        <button class="action-button text-danger" data-action="delete" data-id="${student.id}" title="Eliminar">Eliminar</button>
      </td>
    </tr>`).join("") || `<tr><td colspan="6" class="text-center py-4 text-muted">No se encontraron estudiantes</td></tr>`;
}

function getData() {
  return Object.fromEntries(fields.map((field) => [field, document.querySelector(`#${field}`).value]));
}

form.addEventListener("submit", async (event) => {
  event.preventEvent && event.preventEvent();
  event.preventDefault();
  const data = getData();
  const id = document.querySelector("#studentId").value;
  const response = await fetch(id ? `/api/students/${id}` : "/api/students", {
    method: id ? "PUT" : "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });
  const result = await response.json();
  if (!response.ok) return showMessage(result.error);
  showMessage(id ? "Estudiante actualizado" : "Estudiante registrado", "success");
  resetForm();
  loadStudents();
});

function resetForm() {
  form.reset();
  document.querySelector("#studentId").value = "";
  document.querySelector("#formTitle").textContent = "Registrar estudiante";
  document.querySelector("#saveButton").textContent = "Guardar";
  document.querySelector("#cancelButton").classList.add("d-none");
  message.classList.add("d-none");
}

rows.addEventListener("click", async (event) => {
  const button = event.target.closest("[data-action]");
  if (!button) return;
  const id = button.dataset.id;
  if (button.dataset.action === "delete") {
    if (!confirm("¿Eliminar este estudiante?")) return;
    await fetch(`/api/students/${id}`, { method: "DELETE" });
    loadStudents();
  } else {
    const response = await fetch("/api/students");
    const students = await response.json();
    const student = students.find((item) => item.id === Number(id));
    document.querySelector("#studentId").value = student.id;
    fields.forEach((field) => document.querySelector(`#${field}`).value = student[field]);
    document.querySelector("#formTitle").textContent = "Actualizar estudiante";
    document.querySelector("#saveButton").textContent = "Actualizar";
    document.querySelector("#cancelButton").classList.remove("d-none");
  }
});

document.querySelector("#cancelButton").addEventListener("click", resetForm);
search.addEventListener("input", loadStudents);
loadStudents();
