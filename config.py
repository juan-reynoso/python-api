from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Definimos las variables y sus tipos de datos
    DB_USER: str
    DB_PASSWORD: str
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str

    # Indicamos a Pydantic que busque el archivo .env
    model_config = SettingsConfigDict(env_file=".env")

# Instanciamos la configuración para usarla en otros archivos
settings = Settings()
