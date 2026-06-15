from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPERBASE_URL")
SUPABASE_KEY = os.getenv("SUPERBASE_KEY")

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)