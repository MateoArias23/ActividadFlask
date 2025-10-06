# Proyecto Flask - Sitio Web Básico

Este proyecto es una aplicación web sencilla desarrollada con **Flask**, que contiene tres páginas principales: **Inicio**, **Servicios** y **Contacto**.  
Todas las páginas comparten una plantilla base y se organizan mediante el uso de archivos HTML incluidos y una hoja de estilos CSS.

---

## Estructura del proyecto

/proyecto_flask/
│
├── app.py
├── static/
│ └── css/
│ └── estilos.css
│
└── templates/
├── base.html
├── index.html
├── servicios.html
├── contacto.html
└── includes/
├── header.html
├── navbar.html
└── footer.html

yaml
Copiar código

---

## Descripción técnica

- **Flask:** Framework principal de Python utilizado para crear la aplicación web.  
- **Jinja2:** Sistema de plantillas usado en Flask para extender `base.html` y reutilizar componentes.  
- **HTML5 + CSS3:** Lenguajes utilizados para la estructura y el diseño visual del sitio.  
- **Includes:** Se utilizan para insertar secciones comunes como la barra de navegación (`navbar`), el encabezado (`header`) y el pie de página (`footer`).

---

## Instrucciones de instalación y ejecución

1. **Clonar o descargar el repositorio:**
   ```bash
   git clone https://github.com/MateoArias23/ActividadFlask.git
   cd proyecto_flask
(Opcional) Crear un entorno virtual:

bash
Copiar código
python -m venv venv
source venv/bin/activate     # En macOS/Linux
venv\Scripts\activate        # En Windows
Instalar dependencias necesarias:

bash
Copiar código
pip install flask
Ejecutar la aplicación:

bash
Copiar código
python app.py
Abrir en el navegador:

cpp
Copiar código
http://127.0.0.1:5000
Conceptos aplicados
Estructuración de un proyecto Flask.

Uso de plantillas base con {% extends %} y bloques {% block %}.

Inclusión de componentes comunes mediante {% include %}.

Separación de estilos en archivos estáticos (carpeta /static/css).

Aplicación de principios básicos de diseño y navegación web.

Autores
Integrantes del grupo:

Jackson Smith Jaramillo Silva

Mateo Alejandro Arias Santana

Materia: Fundamentos de Programación Web
Universidad: Corporación Universitaria Minuto de Dios (UNIMINUTO)
Año: 2025