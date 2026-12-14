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
