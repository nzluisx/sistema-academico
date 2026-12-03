# Sistema Web de Registro Académico Universitario

Aplicación web para registrar, listar, buscar, actualizar y eliminar estudiantes. Incluye validación de datos y el campo **Semestre**.

## Tecnologías

- Node.js 20 y módulo HTTP nativo
- HTML, CSS y Bootstrap 5
- Docker
- GitHub Actions
- Docker Hub

## Ejecutar localmente

```bash
npm install
npm start
```

Abrir `http://localhost:8080`.

## Ejecutar pruebas

```bash
npm test
```

## Construir y ejecutar con Docker

```bash
docker build -t sistema-academico .
docker run -d --name sistema-academico -p 8080:8080 sistema-academico
docker ps
```

Comprobar: `http://localhost:8080` y `http://localhost:8080/api/health`.

## Publicar en Docker Hub

Configurar `DOCKERHUB_USERNAME` y `DOCKERHUB_TOKEN` como secrets de GitHub.

```bash
docker login
docker build -t USUARIO/sistema-academico:1.0 .
docker push USUARIO/sistema-academico:1.0
docker pull USUARIO/sistema-academico:1.0
docker run -d -p 8080:8080 USUARIO/sistema-academico:1.0
```

## Workflow

El archivo `.github/workflows/docker.yml` instala Node.js, ejecuta pruebas, construye la imagen y la publica en Docker Hub al realizar `push` en `main` o `develop`. Cada imagen recibe el SHA del commit y la etiqueta `latest`.

## Flujo de colaboración

Los cambios de desarrollo se trabajan en la rama `develop` y se proponen mediante un Pull Request hacia `main`. El workflow valida el código y ejecuta las pruebas antes de integrar los cambios.

## API

- `GET /api/health`
- `GET /api/students`
- `GET /api/students?search=texto`
- `POST /api/students`
- `PUT /api/students/:id`
- `DELETE /api/students/:id`
