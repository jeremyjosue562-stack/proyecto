# Mercado Melchor Ocampo

Aplicación web local para consultar los locales, productos y reseñas del
Mercado Melchor Ocampo.

## Ejecutar localmente

1. Inicia MySQL en XAMPP. La aplicación usa la base
   `mercado`, con el usuario `root` sin contraseña.
2. Instala las dependencias: `pip install -r requirements.txt`.
3. Ejecuta:

```bash
python app.py
```

4. Abre <http://127.0.0.1:5000>. El navegador también se abre automáticamente.

La aplicación requiere que MySQL de XAMPP esté encendido. Si no puede
conectarse, `app.py` termina y muestra un mensaje para iniciar XAMPP.


## Desarrollo

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Variables opcionales:

- `MERCADO_HOST` y `MERCADO_PORT`: interfaz y puerto del servidor.
- `MERCADO_NO_BROWSER=1`: evita abrir el navegador automáticamente.
