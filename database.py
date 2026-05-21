from config import settings
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Reemplaza con tus credenciales reales de PostgreSQL
#SQLALCHEMY_DATABASE_URL = "postgresql://express:12345678@localhost:5432/express_db"

SQLALCHEMY_DATABASE_URL = f"postgresql://{settings.DB_USER}:{settings.DB_PASSWORD}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"

# 2. El motor (Engine) administra las conexiones a la base de datos
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. Cada instancia de SessionLocal será una sesión de base de datos activa
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Esta clase base la usaremos después para crear nuestros modelos (tablas)
Base = declarative_base()

# 5. Función auxiliar para obtener la sesión de la BD y cerrarla al terminar la petición
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


    
