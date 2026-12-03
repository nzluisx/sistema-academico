const test = require("node:test");
const assert = require("node:assert/strict");
const { server, students, validateStudent } = require("../src/server");

function request(path, options = {}) {
  return new Promise((resolve, reject) => {
    const address = server.address();
    const req = require("node:http").request({ host: "127.0.0.1", port: address.port, path, method: options.method || "GET", headers: options.body ? { "Content-Type": "application/json" } : {} }, (res) => {
      let data = "";
      res.on("data", (chunk) => data += chunk);
      res.on("end", () => resolve({ status: res.statusCode, body: data ? JSON.parse(data) : null }));
    });
    req.on("error", reject);
    req.end(options.body ? JSON.stringify(options.body) : undefined);
  });
}

test("validacion rechaza campos obligatorios", () => {
  assert.match(validateStudent({ codigo: "" }), /Campos obligatorios/);
});

test("validacion acepta datos completos", () => {
  assert.equal(validateStudent({ codigo: "2024", nombres: "Juan", apellidos: "Perez", correo: "juan@edu.pe", carrera: "Sistemas", semestre: "1" }), "");
});

test("health responde correctamente", async () => {
  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
  const response = await request("/api/health");
  assert.equal(response.status, 200);
  assert.equal(response.body.status, "ok");
  server.close();
});
