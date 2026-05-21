from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas, database

# Creamos las tablas en la base de datos si no existen
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="API de Productos en Debian 13")

# Ruta 1: Crear un producto (POST)
@app.post("/productos/", response_model=schemas.ProductoResponse)
def crear_producto(producto: schemas.ProductoCreate, db: Session = Depends(database.get_db)):
    nuevo_producto = models.Producto(**producto.model_dump())
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    return nuevo_producto

# Ruta 2: Obtener todos los productos (GET)
@app.get("/productos/", response_model=List[schemas.ProductoResponse])
def listar_productos(db: Session = Depends(database.get_db)):
    return db.query(models.Producto).all()


# Ruta 3: Actualización completa (PUT)
@app.put("/productos/{producto_id}", response_model=schemas.ProductoResponse)
def actualizar_producto_completo(producto_id: int, producto_actualizado: schemas.ProductoCreate, db: Session = Depends(database.get_db)):
    db_producto = db.query(models.Producto).filter(models.Producto.id == producto_id).first()
    if not db_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    # Reemplazamos todos los valores
    db_producto.nombre = producto_actualizado.nombre
    db_producto.precio = producto_actualizado.precio
    
    db.commit()
    db.refresh(db_producto)
    return db_producto

# Ruta 4: Actualización parcial (PATCH)
@app.patch("/productos/{producto_id}", response_model=schemas.ProductoResponse)
def actualizar_producto_parcial(producto_id: int, producto_actualizado: schemas.ProductoUpdate, db: Session = Depends(database.get_db)):
    db_producto = db.query(models.Producto).filter(models.Producto.id == producto_id).first()
    if not db_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    # Convertimos los datos enviados en un diccionario excluyendo lo que no se envió
    datos_actualizados = producto_actualizado.model_dump(exclude_unset=True)
    
    # Modificamos solo los campos presentes en el diccionario
    for campo, valor in datos_actualizados.items():
        setattr(db_producto, campo, valor)
        
    db.commit()
    db.refresh(db_producto)
    return db_producto

# Ruta 5: Eliminar un producto (DELETE)
@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int, db: Session = Depends(database.get_db)):
    db_producto = db.query(models.Producto).filter(models.Producto.id == producto_id).first()
    if not db_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    db.delete(db_producto)
    db.commit()
    return {"ok": True, "mensaje": f"Producto con ID {producto_id} eliminado exitosamente"}
