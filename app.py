from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Configuración de conexión con MySQL (phpMyAdmin / XAMPP)
def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="belstar",
        password="belstar123",
        database="belstar_db"
    )
    return connection

@app.route('/')
def index():
    return render_template('index.html', title="Inicio | BELSTAR")

@app.route('/sobre-nosotros')
def sobre():
    return render_template('sobre.html', title="Sobre Nosotros | BELSTAR")

@app.route('/contacto', methods=['GET', 'POST'])
def contacto():
    enviado = False
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        correo = request.form.get('correo')
        mensaje = request.form.get('mensaje')
        
        # Conexión e inserción en la BD
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "INSERT INTO contactos (nombre, correo, mensaje) VALUES (%s, %s, %s)"
        cursor.execute(query, (nombre, correo, mensaje))
        conn.commit()
        cursor.close()
        conn.close()
        
        enviado = True
        
    return render_template('contacto.html', title="Contáctenos | BELSTAR", enviado=enviado)

if __name__ == '__main__':
    app.run(debug=True)