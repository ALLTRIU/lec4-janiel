from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    # Datos que enviamos a la plantilla Jinja2
    user_info = {
        "name": "Janiel Valentin Nieves",
        "course": "Desarrollo de Microservicios",
        "lesson": "Lección 4 - Jinja2"
    }
    # Renderizamos una página HTML usando Jinja2
    return render_template('index.html', user=user_info)

@app.route('/api/status')
def status():
    return jsonify({"db_status": "Connected", "orm": "SQLAlchemy Ready"})

if __name__ == '__main__':
    app.run(debug=True)