""" Configuracion centralizada del backend
Lee las variables de entorno desde el archivo .env y las expone como un objero `sertings` para uso en todo el proyecto """
import os
from dotenv import load_dotenv

# Craga las variables del archivo .env al entorno del sistema
load_dotenv()

class Settings:
    """ Configuracion del backend, leida desde variables de entorno """

    # Credenciales de postgreSQL (con valore por defecto para desarrollo)
    DB_USER: str = os.getenv("DB_USER", "postgres")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "postgres")
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_PORT: str = os.getenv("DB_PORT", "5432")
    DB_NAME: str = os.getenv("DB_NAME", "portfolio_tracker")

    # URL de conexcion a postgreSQL (formato SQLAlchemy)
    DATABASE_URL: str = (
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

# Instancia unica de configuracion que se importa desde otros modulos
settings = Settings()