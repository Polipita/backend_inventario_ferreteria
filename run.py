# Archivo: run.py
from app import create_app

# Creamos la aplicación usando la fábrica que definiste en app/__init__.py
app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)