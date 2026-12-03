const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");
const { URL } = require("node:url");

const PORT = Number(process.env.PORT || 8080);
const PUBLIC_DIR = path.join(__dirname, "..", "public");

const students = [
  { id: 1, codigo: "2024001", nombres: "Ana Sofia", apellidos: "Perez Quispe", correo: "ana.perez@universidad.edu", carrera: "Ingeniería de Sistemas", semestre: "5" },
  { id: 2, codigo: "2024002", nombres: "Luis Miguel", apellidos: "Torres Ramos", correo: "luis.torres@universidad.edu", carrera: "Administración", semestre: "3" }
];

function json(response, status, data) {
  response.writeHead(status, { "Content-Type": "application/json; charset=utf-8" });
  response.end(JSON.stringify(data));
}

function validateStudent(body, isUpdate = false) {
  const required = ["codigo", "nombres", "apellidos", "correo", "carrera", "semestre"];
  const missing = required.filter((field) => !String(body[field] || "").trim());
  if (missing.length) return `Campos obligatorios: ${missing.join(", ")}`;
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(body.correo.trim())) return "Ingrese un correo valido";
  return "";
}

function serveStatic(requestPath, response) {
  const cleanPath = requestPath === "/" ? "/index.html" : requestPath;
  const filePath = path.resolve(PUBLIC_DIR, "." + cleanPath);
  if (!filePath.startsWith(PUBLIC_DIR)) return json(response, 403, { error: "Acceso denegado" });

  fs.readFile(filePath, (error, content) => {
    if (error) return json(response, 404, { error: "Recurso no encontrado" });
    const extension = path.extname(filePath);
    const types = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript" };
    response.writeHead(200, { "Content-Type": `${types[extension] || "application/octet-stream"}; charset=utf-8` });
    response.end(content);
  });
}

function readBody(request) {
  return new Promise((resolve, reject) => {
    let body = "";
    request.on("data", (chunk) => {
      body += chunk;
      if (body.length > 1_000_000) {
        request.destroy();
        reject(new Error("Solicitud demasiado grande"));
      }
    });
    request.on("end", () => {
      try { resolve(body ? JSON.parse(body) : {}); }
      catch { reject(new Error("JSON invalido")); }
    });
  });
}

const server = http.createServer(async (request, response) => {
  const url = new URL(request.url, `http://${request.headers.host || "localhost"}`);

  if (url.pathname === "/api/health" && request.method === "GET") {
    return json(response, 200, { status: "ok", service: "Sistema Academico" });
  }

  if (url.pathname === "/api/students" && request.method === "GET") {
    const search = (url.searchParams.get("search") || "").trim().toLowerCase();
    const result = search
      ? students.filter((student) => `${student.codigo} ${student.nombres} ${student.apellidos}`.toLowerCase().includes(search))
      : students;
    return json(response, 200, result);
  }

  if (url.pathname === "/api/students" && request.method === "POST") {
    try {
      const body = await readBody(request);
      const error = validateStudent(body);
      if (error) return json(response, 400, { error });
      if (students.some((student) => student.codigo === body.codigo.trim())) {
        return json(response, 409, { error: "El codigo ya esta registrado" });
      }
      const student = { id: students.reduce((max, item) => Math.max(max, item.id), 0) + 1, codigo: body.codigo.trim(), nombres: body.nombres.trim(), apellidos: body.apellidos.trim(), correo: body.correo.trim(), carrera: body.carrera.trim(), semestre: body.semestre.trim() };
      students.push(student);
      return json(response, 201, student);
    } catch (error) { return json(response, 400, { error: error.message }); }
  }

  const match = url.pathname.match(/^\/api\/students\/(\d+)$/);
  if (match) {
    const id = Number(match[1]);
    const index = students.findIndex((student) => student.id === id);
    if (index === -1) return json(response, 404, { error: "Estudiante no encontrado" });

    if (request.method === "PUT") {
      try {
        const body = await readBody(request);
        const error = validateStudent(body, true);
        if (error) return json(response, 400, { error });
        if (students.some((student) => student.id !== id && student.codigo === body.codigo.trim())) {
          return json(response, 409, { error: "El codigo ya esta registrado" });
        }
        students[index] = { ...students[index], codigo: body.codigo.trim(), nombres: body.nombres.trim(), apellidos: body.apellidos.trim(), correo: body.correo.trim(), carrera: body.carrera.trim(), semestre: body.semestre.trim() };
        return json(response, 200, students[index]);
      } catch (error) { return json(response, 400, { error: error.message }); }
    }

    if (request.method === "DELETE") {
      const deleted = students.splice(index, 1)[0];
      return json(response, 200, deleted);
    }
  }

  if (request.method === "GET") return serveStatic(url.pathname, response);
  json(response, 404, { error: "Ruta no encontrada" });
});

if (require.main === module) server.listen(PORT, "0.0.0.0", () => console.log(`Sistema Academico disponible en http://localhost:${PORT}`));

module.exports = { server, students, validateStudent };
