from flask import Flask, render_template, request, redirect, url_for
import sqlite3
 
app = Flask(__name__)
 
DB_NAME = 'database.db'
 
 
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS usuarios (
                        codigo INTEGER PRIMARY KEY AUTOINCREMENT,
                        nombre TEXT NOT NULL
                    )''')
    conn.commit()
    conn.close()
 
 
@app.route('/')
def index():
    return render_template('index.html')
 
 
@app.route('/agregar', methods=['GET', 'POST'])
def agregar():
    if request.method == 'POST':
        nombre = request.form['nombre']
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO usuarios (nombre) VALUES (?)', (nombre,))
        conn.commit()
        conn.close()
        return redirect(url_for('listar'))
 
    return render_template('agregar.html')
 
 
@app.route('/listar')
def listar():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM usuarios')
    usuarios = cursor.fetchall()
    conn.close()
    return render_template('listar.html', usuarios=usuarios)
 
 
@app.route('/eliminar/<int:codigo>')
def eliminar(codigo):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM usuarios WHERE codigo = ?', (codigo,))
    conn.commit()
    conn.close()
    return redirect(url_for('listar'))
 
 
if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
