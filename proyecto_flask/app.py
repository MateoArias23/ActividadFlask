# app.py

from flask import Flask, render_template

# Inicializa la aplicación Flask
app = Flask(__name__)

# Definición de la ruta para la página de Inicio
@app.route('/')
def inicio():
    # Renderiza el template index.html
    return render_template('index.html')

# Definición de la ruta para la página de Servicios
@app.route('/servicios')
def servicios():
    # Renderiza el template servicios.html
    return render_template('servicios.html')

# Definición de la ruta para la página de Contacto
@app.route('/contacto')
def contacto():
    # Renderiza el template contacto.html
    return render_template('contacto.html')

# Punto de entrada para ejecutar la aplicación
if __name__ == '__main__':
    # Ejecuta el servidor de desarrollo. 'debug=True' permite recargas automáticas.
    app.run(debug=True)