from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import re
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, 'empleados.db')

app = Flask(__name__)
app.secret_key = 'clave_secreta'
DATABASE = 'empleados.db'


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS empleados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            cedula TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            telefono TEXT NOT NULL,
            direccion TEXT NOT NULL,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()


@app.route('/')
def index():
    busqueda = request.args.get('q')
    conn = get_db()

    if busqueda:
        empleados = conn.execute('''
            SELECT * FROM empleados
            WHERE nombre LIKE ? OR apellido LIKE ? OR cedula LIKE ?
            ORDER BY id DESC
        ''', (f'%{busqueda}%', f'%{busqueda}%', f'%{busqueda}%')).fetchall()
    else:
        empleados = conn.execute('SELECT * FROM empleados ORDER BY id DESC').fetchall()

    conn.close()
    return render_template('index.html', empleados=empleados)


@app.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nombre = request.form['nombre'].strip()
        apellido = request.form['apellido'].strip()
        cedula = request.form['cedula'].strip()
        email = request.form['email'].strip()
        telefono = request.form['telefono'].strip()
        direccion = request.form['direccion'].strip()

        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            flash('Email inválido', 'error')
            return redirect(url_for('crear'))

        try:
            conn = get_db()
            conn.execute('''
                INSERT INTO empleados (nombre, apellido, cedula, email, telefono, direccion)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (nombre, apellido, cedula, email, telefono, direccion))
            conn.commit()
            conn.close()
            flash('Empleado registrado correctamente', 'success')
            return redirect(url_for('index'))
        except sqlite3.IntegrityError:
            flash('Cédula o email ya existen', 'error')

    return render_template('crear.html')


@app.route('/ver/<int:id>')
def ver(id):
    conn = get_db()
    empleado = conn.execute('SELECT * FROM empleados WHERE id = ?', (id,)).fetchone()
    conn.close()

    if empleado is None:
        flash('Empleado no encontrado', 'error')
        return redirect(url_for('index'))

    return render_template('ver.html', empleado=empleado)


@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    conn = get_db()
    empleado = conn.execute('SELECT * FROM empleados WHERE id = ?', (id,)).fetchone()

    if empleado is None:
        conn.close()
        flash('Empleado no encontrado', 'error')
        return redirect(url_for('index'))

    if request.method == 'POST':
        nombre = request.form['nombre'].strip()
        apellido = request.form['apellido'].strip()
        cedula = request.form['cedula'].strip()
        email = request.form['email'].strip()
        telefono = request.form['telefono'].strip()
        direccion = request.form['direccion'].strip()

        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            flash('Email inválido', 'error')
            return redirect(url_for('editar', id=id))

        try:
            conn.execute('''
                UPDATE empleados
                SET nombre=?, apellido=?, cedula=?, email=?, telefono=?, direccion=?
                WHERE id=?
            ''', (nombre, apellido, cedula, email, telefono, direccion, id))
            conn.commit()
            conn.close()
            flash('Empleado actualizado correctamente', 'success')
            return redirect(url_for('index'))
        except sqlite3.IntegrityError:
            flash('Cédula o email ya existen', 'error')

    conn.close()
    return render_template('editar.html', empleado=empleado)


@app.route('/eliminar/<int:id>')
def eliminar(id):
    conn = get_db()
    conn.execute('DELETE FROM empleados WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Empleado eliminado correctamente', 'success')
    return redirect(url_for('index'))


if __name__ == '__main__':
    init_db()
    app.run(debug=True) 