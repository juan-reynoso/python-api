from pydantic import BaseModel
from typing import Optional

# Esquema base: Lo que se comparte al crear o leer
class ProductoBase(BaseModel):
    nombre: str
    precio: float


# Lo que el usuario envía al crear un producto (¡justo lo que dijiste!)
class ProductoCreate(ProductoBase):
    pass

# Lo que la API devuelve (incluye el ID que genera la base de datos)
class ProductoResponse(ProductoBase):
    id: int

    class Config:
        from_attributes = True

# Esquema para actualización parcial (PATCH) - Todo es opcional
class ProductoUpdate(BaseModel):
    nombre: Optional[str] = None
    precio: Optional[float] = None
