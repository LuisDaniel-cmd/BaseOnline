import os
import psycopg
from flask import Flask, render_template, request, redirect
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

def get_db_connection():
    conn = psycopg.connect(os.environ['DATABASE_URL'])
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    with conn.cursor() as cur:
        # Ordenamos por id para ver las más nuevas al final
        cur.execute("SELECT * FROM tasks ORDER BY id ASC;")
        tasks = cur.fetchall()
    conn.close()
    return render_template('index.html', tasks=tasks)

# Nueva ruta para manejar la adición de tareas
@app.route('/add', methods=['POST'])
def add_task():
    # Obtenemos la descripción de la tarea del formulario
    description = request.form['description']
    
    conn = get_db_connection()
    with conn.cursor() as cur:
        # Ejecutamos el comando SQL para insertar la nueva tarea
        cur.execute("INSERT INTO tasks (description) VALUES (%s)", (description,))
    # Guardamos los cambios en la base de datos
    conn.commit()
    conn.close()
    
    # Redirigimos al usuario a la página principal
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)