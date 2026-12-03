from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase.pdfmetrics import stringWidth

OUTPUT = "DOCUMENTO_TECNICO.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleBlue", parent=styles["Title"], fontSize=23, leading=28, alignment=TA_CENTER, textColor=colors.HexColor("#155eef"), spaceAfter=18))
styles.add(ParagraphStyle(name="HeadingBlue", parent=styles["Heading1"], textColor=colors.HexColor("#155eef"), spaceBefore=12, spaceAfter=8))
styles.add(ParagraphStyle(name="SubBlue", parent=styles["Heading2"], textColor=colors.HexColor("#274c77"), spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyES", parent=styles["BodyText"], fontSize=9.5, leading=13, alignment=0, spaceAfter=6))
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=8, leading=11))

doc = SimpleDocTemplate(OUTPUT, pagesize=A4, rightMargin=1.7*cm, leftMargin=1.7*cm, topMargin=1.5*cm, bottomMargin=1.5*cm)
story = []

def h(text): story.append(Paragraph(text, styles["HeadingBlue"]))
def sh(text): story.append(Paragraph(text, styles["SubBlue"]))
def p(text): story.append(Paragraph(text, styles["BodyES"]))
def bullets(items):
    for item in items:
        story.append(Paragraph("• " + item, styles["BodyES"]))

def table(headers, rows, widths=None):
    data = [[Paragraph(str(x), styles["Small"]) for x in headers]]
    data += [[Paragraph(str(x), styles["Small"]) for x in row] for row in rows]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#155eef")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#cbd5e1")),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#eef4ff")]),
        ("LEFTPADDING",(0,0),(-1,-1),5),
        ("RIGHTPADDING",(0,0),(-1,-1),5),
        ("TOPPADDING",(0,0),(-1,-1),4),
        ("BOTTOMPADDING",(0,0),(-1,-1),4),
    ]))
    story.append(t)
    story.append(Spacer(1, 8))

story.append(Spacer(1, 2*cm))
story.append(Paragraph("TAREA PRÁCTICA CALIFICADA", styles["TitleBlue"]))
story.append(Paragraph("Despliegue Automatizado de Aplicaciones con Docker Hub y GitHub Actions", styles["Heading2"]))
story.append(Spacer(1, 1*cm))
story.append(Paragraph("Sistema Web de Registro Académico Universitario", styles["Heading1"]))
story.append(Spacer(1, 2*cm))
story.append(Paragraph("<b>Curso:</b> Herramientas de Desarrollo", styles["BodyES"]))
story.append(Paragraph("<b>Área:</b> Ingeniería de Software / Desarrollo de Aplicaciones Web / DevOps", styles["BodyES"]))
story.append(Paragraph("<b>Puntaje:</b> 20 puntos", styles["BodyES"]))
story.append(Paragraph("<b>Fecha:</b> 3 de diciembre de 2026", styles["BodyES"]))
story.append(PageBreak())

h("Capítulo 1. Introducción")
sh("1.1 Descripción del problema")
p("Una empresa universitaria requiere administrar estudiantes sin depender de procesos manuales y poco trazables. La modificación del código, las pruebas, la construcción de la aplicación, la creación y publicación de la imagen Docker, así como el despliegue, deben convertirse en un flujo repetible.")
sh("1.2 Justificación")
p("Docker permite empaquetar la aplicación con sus dependencias; GitHub ofrece control de versiones y colaboración; GitHub Actions automatiza integración y publicación; Docker Hub distribuye imágenes versionadas. La combinación reduce errores humanos, mejora la trazabilidad y facilita el trabajo remoto.")
sh("1.3 Objetivos")
bullets([
"Implementar CRUD de estudiantes con código, nombres, apellidos, correo, carrera y semestre.",
"Crear y ejecutar la aplicación mediante Docker.",
"Publicar imágenes versionadas en Docker Hub.",
"Configurar un workflow de GitHub Actions.",
"Documentar pruebas, evidencias, ventajas y limitaciones."
])

h("Capítulo 2. Marco conceptual")
conceptos = [
("Despliegue","Proceso de llevar una aplicación desde el código generado hasta un entorno donde los usuarios puedan utilizarla."),
("Contenedor","Unidad ejecutable aislada que incluye la aplicación y sus dependencias, basada en una imagen."),
("Imagen Docker","Plantilla inmutable que contiene el sistema mínimo, dependencias, configuración y aplicación."),
("Dockerfile","Archivo con instrucciones para construir una imagen Docker."),
("Docker Hub","Registro público o privado de imágenes Docker."),
("GitHub","Plataforma de control de versiones y colaboración basada en Git."),
("GitHub Actions","Servicio de automatización asociado al repositorio para ejecutar CI/CD."),
("CI/CD","Integración continua (validar cambios) y entrega/despliegue continuo (llevar cambios aprobados a entornos posteriores."),
("Volumen","Almacenamiento persistente administrado por Docker."),
("Red Docker","Mecanismo de comunicación entre contenedores."),
("Secret","Dato sensible cifrado y disponible al workflow sin escribirlo en el repositorio.")
]
table(["Concepto","Explicación"], conceptos, [3.5*cm, 12.5*cm])

h("2.1 Análisis de despliegue")
preguntas = [
("¿Qué es el despliegue?","Es el proceso de colocar una versión aprobada de una aplicación en un entorno disponible."),
("Manual vs. automatizado","El manual requiere ejecutar comandos y configuración por una persona; el automatizado usa instrucciones reproducibles activadas por eventos."),
("Problemas manuales","Errores humanos, pérdida de tiempo, falta de repetibilidad, dificultad de diagnóstico y baja trazabilidad."),
("Ventajas de Docker","Portabilidad, consistencia, aislamiento, despliegues rápidos y escalables."),
("Imagen vs. contenedor","La imagen es la plantilla persistente; el contenedor es una instancia ejecutándose."),
("Docker Hub","Distribuye imágenes mediante repositorios, tags y registros."),
("GitHub","Guarda código, historial, ramas, Pull Requests e Issues."),
("GitHub Actions","Ejecuta jobs en runners según triggers, utilizando steps y secrets."),
("Relación entre plataformas","GitHub activa Actions ante un push; Actions prueba y construye; Docker Hub recibe la imagen."),
("Riesgos de seguridad","Credenciales expuestas, dependencias vulnerables, ejecución como root, imágenes sin escaneo y permisos excesivos."),
("Datos sensibles","Contraseñas, tokens, claves privadas, credenciales de bases de datos y certificados privados."),
("Trabajo colaborativo","Permite revisar cambios, crear ramas, automatizar validaciones y descargar versiones desde cualquier ubicación.")
]
table(["Pregunta","Respuesta"], preguntas, [5*cm, 11*cm])

h("2.2 Rol de las plataformas")
sh("GitHub")
p("Los repositorios almacenan código e historial. Las ramas permiten trabajar aislado, los Pull Requests revisan e integran cambios, los Issues gestionan tareas y el historial permite auditoría.")
sh("Docker")
p("Las imágenes se construyen con Dockerfile. Los contenedores ejecutan la aplicación; los volúmenes conservan datos; las redes conectan servicios; el registro almacena imágenes.")
sh("Docker Hub")
p("Permite crear repositorios, asignar tags, versionar imágenes, publicar nuevas versiones y descargar imágenes mediante docker pull.")
sh("GitHub Actions")
p("Los workflows contienen jobs; los jobs se ejecutan en runners y agrupan steps. Los triggers activan el flujo y los secrets almacenan credenciales.")

story.append(PageBreak())
h("Capítulo 3. Desarrollo")
sh("3.1 Aplicación")
p("Se desarrolló con Node.js 20 y el módulo HTTP nativo, sin almacenar datos en una base externa. Los datos viven en memoria y permiten demostrar las operaciones CRUD. El frontend utiliza HTML, CSS y Bootstrap.")
sh("3.2 Funcionalidades")
table(["Funcionalidad","Implementación"], [
["Registrar","POST /api/students"],
["Listar","GET /api/students"],
["Actualizar","PUT /api/students/:id"],
["Eliminar","DELETE /api/students/:id"],
["Buscar","GET /api/students?search=texto"],
["Validar","Campos obligatorios y formato de correo"],
["Semestre","Campo agregado al modelo y formulario"]
], [5*cm,11*cm])

sh("3.3 Arquitectura")
p("Arquitectura utilizada:")
table(["Componente","Responsabilidad"], [
["Navegador","Presenta la interfaz y consume la API REST."],
["Aplicación Node.js","Gestiona rutas HTTP, validaciones y CRUD."],
["Contenedor Docker","Ejecuta la aplicación de forma aislada en el puerto 8080."],
["GitHub","Almacena código y activa el workflow."],
["GitHub Actions","Prueba, construye y publica."],
["Docker Hub","Versiona y distribuye la imagen."]
], [5*cm,11*cm])

sh("3.4 Diagrama de arquitectura/despliegue")
diagram = [
["Desarrollador","Git Push","GitHub","Push trigger","GitHub Actions","Build/Test/Push","Docker Hub","docker pull","Servidor Docker","Contenedor"]
]
table(["1","2","3","4","5","6","7","8","9","10"], diagram, [1.55*cm]*10)
for i in range(1,10):
    story.append(Spacer(1, 1))
story.append(Paragraph("Desarrollador → GitHub → GitHub Actions → Docker Hub → Servidor destino → Contenedor aplicación", styles["Small"]))

sh("3.5 Estructura del proyecto")
p("sistema-academico/ con src/, public/, test/, .github/workflows/docker.yml, Dockerfile, package.json, package-lock.json, README.md y .gitignore.")

sh("3.6 Configuración de Docker")
p("El Dockerfile usa node:20-alpine, establece /app como directorio de trabajo, copia package.json, instala dependencias, copia el código y recursos, expone el puerto 8080 y ejecuta node src/server.js.")

sh("3.7 GitHub Actions")
p("El workflow se activa ante push en main o develop y Pull Requests hacia main. Descarga el repositorio, configura Node 20, ejecuta npm ci y npm test, construye la imagen y la publica en Docker Hub solo en pushes.")
p("Las etiquetas generadas son el SHA completo del commit y latest. Los secrets necesarios son DOCKERHUB_USERNAME y DOCKERHUB_TOKEN.")
p("<b>Advertencia:</b> almacenar una contraseña o token directamente dentro del workflow permite que cualquiera con acceso al repositorio lo copie y utilice la cuenta. También puede quedar en el historial, logs o forks.")

story.append(PageBreak())
h("Capítulo 4. Pruebas")
table(["Prueba","Resultado esperado","Evidencia/Comando"], [
["Aplicación local","Disponible en puerto 8080","npm start"],
["Prueba unitaria","Validaciones ejecutadas","npm test"],
["Construir imagen","Imagen creada","docker build -t sistema-academico ."],
["Ejecutar contenedor","Contenedor activo","docker run -d -p 8080:8080 sistema-academico"],
["Comprobar servicio","Respuesta OK","http://localhost:8080/api/health"],
["Push GitHub","Workflow iniciado","git push origin main"],
["Construcción automática","Imagen con SHA","GitHub Actions"],
["Publicación","Imagen disponible","Docker Hub"],
["Descarga","Imagen funcional","docker pull USUARIO/sistema-academico:latest"]
], [4*cm,5*cm,7*cm])

sh("4.1 Comandos de evidencia")
for line in [
"npm test",
"docker build -t sistema-academico .",
"docker run -d --name sistema-academico -p 8080:8080 sistema-academico",
"docker ps",
"docker logs sistema-academico",
"docker login",
"docker tag sistema-academico USUARIO/sistema-academico:1.0",
"docker push USUARIO/sistema-academico:1.0",
"docker pull USUARIO/sistema-academico:1.0"
]: story.append(Paragraph(line, styles["Small"]))

p("Capturas a incorporar: aplicación, estructura, Dockerfile, construcción, contenedor activo, navegador, repositorio GitHub, commits, Pull Request, Docker Hub, workflow exitoso, secrets y nueva versión.")

h("Capítulo 5. Análisis de la solución")
analysis = [
("Problema resuelto por Docker","Proporciona el mismo entorno de ejecución en desarrollo, CI y servidor."),
("Ventajas de contenedores","Portabilidad, aislamiento, despliegues rápidos, escalado y control de versiones."),
("Directo vs. contenedor","La ejecución directa depende de la configuración del servidor; el contenedor incluye sus dependencias."),
("Colaboración en GitHub","Ramas, revisiones, Pull Requests, Issues e historial permiten trabajar simultáneamente."),
("Contribución de ramas","Aíslan funcionalidades y permiten probar antes de integrar."),
("Ventajas de Pull Request","Revisión visible, discusión, validaciones automáticas y autorización antes de fusionar."),
("Automatizado","Checkout, Node.js, pruebas, build Docker, login, tagging y push."),
("Eliminado manualmente","Compilación repetitiva, publicación manual y selección manual de etiquetas."),
("Si falla el workflow","Se detiene el flujo posterior, se registra el error y no se publica una nueva imagen."),
("Agregar pruebas","Añadir archivos de test y ejecutar npm test o un comando equivalente en un step."),
("Función de Docker Hub","Almacena y distribuye la versión aprobada."),
("Imágenes versionadas","Permiten reproducibilidad, rollback y despliegue por ambiente."),
("Uso por ambientes","latest para desarrollo, tags stables para producción y SHA para auditoría."),
("Productividad","Reduce esperas y tareas repetitivas."),
("Reducción de errores","Usa el mismo proceso y validaciones en todos los cambios."),
("Trabajo remoto","El equipo comparte repositorio, revisiones y artefactos centralizados."),
("Trazabilidad","El commit, SHA, run de Actions y tag permiten identificar una versión."),
("Actividades manuales","Revisión de código, aprobación, configuración inicial y despliegue final.")
]
table(["Pregunta","Análisis"], analysis, [5*cm,11*cm])

sh("Análisis comparativo")
table(["Característica","Manual","Automatizado"], [
["Construcción","Manual","Automática"],
["Pruebas","Manual","Automatizada"],
["Creación de imagen","Manual","Automática"],
["Publicación","Manual","Automática"],
["Errores humanos","Mayor posibilidad","Menor posibilidad"],
["Trazabilidad","Limitada","Alta"],
["Tiempo","Mayor","Menor"],
["Repetibilidad","Baja","Alta"],
["Trabajo remoto","Limitado","Facilitado"],
["Versionamiento","Manual","Automatizable"]
], [5*cm,5*cm,6*cm])

story.append(PageBreak())
h("Capítulo 6. Conclusiones")
for i, text in enumerate([
"El contenedor Docker permitió empaquetar la aplicación y sus requisitos de ejecución de manera reproducible.",
"GitHub Actions automatizó las pruebas y la construcción de imágenes ante cambios aprobados.",
"Docker Hub aporta una distribución centralizada y versionada de los artefactos.",
"Los secrets separan las credenciales del código fuente y reducen el riesgo de exposición.",
"El flujo mejora la trazabilidad porque la imagen puede relacionarse con el SHA del commit.",
"La solución disminuye tareas manuales, pero requiere revisión continua de dependencias y seguridad."
], 1):
    story.append(Paragraph(f"{i}. {text}", styles["BodyES"]))

h("Capítulo 7. Recomendaciones")
for i, text in enumerate([
"Añadir una base de datos persistente para reemplazar el almacenamiento en memoria.",
"Implementar escaneo de vulnerabilidades y ejecución de pruebas de integración.",
"Usar etiquetas semánticas v1.0, v1.1 y latest, además del SHA.",
"Aplicar protección de ramas y aprobación obligatoria en Pull Requests.",
"Ejecutar el contenedor con un usuario no privilegiado y revisar el tamaño de la imagen."
], 1):
    story.append(Paragraph(f"{i}. {text}", styles["BodyES"]))

h("Entregables")
table(["Entregable","Contenido"], [
["Código","Aplicación, frontend, API y pruebas"],
["Repositorio GitHub","Código, ramas, commits y workflow"],
["Docker Hub","Imágenes latest y por SHA"],
["Workflow",".github/workflows/docker.yml"],
["Documento PDF","Este documento técnico"],
["Diagrama","Arquitectura presentada en el Capítulo 3"]
], [5*cm,11*cm])

doc.build(story)
print(OUTPUT)
