#import os
#from flask import Flask, render_template, request
#from supabase import create_client, Client
#from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

# Recuperación de credenciales del entorno
url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

# Inicialización del cliente de Supabase
supabase: Client = create_client(url, key)

@app.route('/', methods=['GET'])
def inicio():
    # Renderiza la página principal con el formulario
    return render_template('index.html')

@app.route('/guardar', methods=['POST'])
def guardar():
    try:
        # 1. Obtención de datos del formulario HTML
        stock = request.form.get('stock')
        precio_producto = request.form.get('precio_producto')
        nombre_completo = request.form.get('nombre_producto')
        pago_producto = request.form.get('pago_producto')

        # 2. Conversión explícita de tipos de datos (Casting)
        # Convertir la edad enviada como texto a número entero
        edad_entero = int(edad_texto)
        
        # El checkbox envía 'si' si está marcado, o None si no lo está
        acepta_reglamento_bool = True if acepta_reglamento_valor == "si" else False

        # 3. Construcción del diccionario (Llaves deben coincidir exactamente con Supabase)
        datos = {
            "stock": stock,
            "precio_producto": precio_producto,
            "nombre_completo": nombre_completo,
            "pago_producto": pago_producto,
        }

        # 4. Inserción de datos en la tabla de Supabase
        respuesta = supabase.table('registro_ventas').insert(datos).execute()

        # Retornar vista con mensaje de éxito
        return render_template('index.html', mensaje="¡Registro guardado exitosamente en Supabase!", error=False)

    except Exception as e:
        # Captura de errores y despliegue en la interfaz
        return render_template('index.html', mensaje=f"Error al guardar: {str(e)}", error=True)

if __name__ == '__main__':
    # Configuración del servidor para entorno Codespaces (host 0.0.0.0 es indispensable)
    app.run(host='0.0.0.0', port=5000, debug=True)
