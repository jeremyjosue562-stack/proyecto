# Importamos las librerías que vamos a utilizar
import os
import threading
import webbrowser
import pymysql

# Importamos la aplicación y la función para crear la base de datos
from app import create_app
from app.seed import init_db

# Creamos la aplicación
app = create_app()


# Esta función revisa si MySQL está encendido
# y crea la base de datos si todavía no existe.
def ensure_xampp_database():

    try:
        # Nos conectamos al servidor de MySQL
        connection = pymysql.connect(
            host='127.0.0.1',      # Dirección del servidor
            user='root',           # Usuario de MySQL
            password='',           # Contraseña (en XAMPP normalmente está vacía)
            port=3306,             # Puerto por defecto de MySQL
            charset='utf8mb4'      # Permite guardar caracteres especiales
        )

        # Creamos un cursor para ejecutar instrucciones SQL
        with connection.cursor() as cursor:

            # Esta consulta crea la base de datos si aún no existe
            cursor.execute(
                'CREATE DATABASE IF NOT EXISTS `mercado` '
                'CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci'
            )

        # Guardamos los cambios
        connection.commit()

        # Cerramos la conexión
        connection.close()

    except pymysql.MySQLError as error:

        # Si ocurre un error, se muestra este mensaje
        print("[ERROR] No se pudo conectar a MySQL.")
        print("Enciende MySQL en XAMPP y vuelve a ejecutar app.py.")
        print(f"Detalle: {error}")

        # Se termina el programa
        raise SystemExit(1) from error


# Aquí empieza el programa
if __name__ == "__main__":

    # Obtenemos el host y el puerto donde correrá la aplicación
    host = os.environ.get("MERCADO_HOST", "127.0.0.1")
    port = int(os.environ.get("MERCADO_PORT", "5000"))

    # Revisamos que exista la base de datos
    ensure_xampp_database()

    # Entramos al contexto de la aplicación
    with app.app_context():

        # Creamos las tablas y agregamos datos iniciales
        seeded = init_db(app)

        if seeded:
            print("Datos iniciales cargados en MySQL.")
        else:
            print("Base de datos MySQL lista.")

    # Creamos la dirección donde se abrirá la página
    url = f"http://{host}:{port}"

    # Abre automáticamente el navegador
    if os.environ.get("MERCADO_NO_BROWSER") != "1":
        threading.Timer(
            1.2,
            lambda: webbrowser.open(url)
        ).start()

    # Muestra la dirección en la consola
    print(f"Mercado Melchor Ocampo: {url}")

    # Inicia el servidor para que funcione la página web
    try:
        app.run(host=host, port=port)

    # Si detenemos el programa con Ctrl + C, simplemente termina
    except KeyboardInterrupt:
        pass