import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Cargamos las variables de entorno (.env)
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError("Error: Credenciales de Supabase no encontradas en el archivo .env")

# Creamos la conexión para que otros archivos la usen
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
