from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import LibroDB
from app.schemas import LibroCreate, LibroResponse, LibroUpdate

router = APIRouter(prefix="/libros", tags=["Libros"])

# 1. Crear libro
@router.post(
    "/",
    response_model=LibroResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un nuevo libro"
)
def crear_libro(libro: LibroCreate, db: Session = Depends(get_db)):
    nuevo_libro = LibroDB(**libro.model_dump())
    db.add(nuevo_libro)
    db.commit()
    db.refresh(nuevo_libro)
    return nuevo_libro

# 2. Listar libros (con filtros opcionales)
@router.get(
    "/",
    response_model=List[LibroResponse],
    summary="Listar y filtrar libros"
)
def listar_libros(
    genero: Optional[str] = Query(default=None, description="Filtrar por género"),
    disponible: Optional[bool] = Query(default=None, description="Filtrar por disponibilidad (true/false)"),
    db: Session = Depends(get_db)
):
    consulta = db.query(LibroDB)
    if genero:
        consulta = consulta.filter(LibroDB.genero.ilike(f"%{genero}%"))
    if disponible is not None:
        consulta = consulta.filter(LibroDB.disponible == disponible)
    return consulta.all()

# 3. Obtener un libro por ID
@router.get(
    "/{libro_id}",
    response_model=LibroResponse,
    summary="Buscar libro por ID",
    responses={404: {"description": "Libro no encontrado"}}
)
def obtener_libro(
    libro_id: int = Path(..., ge=1, description="ID del libro", example=1),
    db: Session = Depends(get_db)
):
    libro = db.query(LibroDB).filter(LibroDB.id == libro_id).first()
    if not libro:
        raise HTTPException(status_code=404, detail=f"Libro con ID {libro_id} no encontrado")
    return libro

# 4. Actualizar un libro
@router.put(
    "/{libro_id}",
    response_model=LibroResponse,
    summary="Actualizar datos de un libro",
    responses={404: {"description": "Libro no encontrado"}}
)
def actualizar_libro(
    libro_id: int = Path(..., ge=1, example=1),
    datos: LibroUpdate = ...,
    db: Session = Depends(get_db)
):
    libro = db.query(LibroDB).filter(LibroDB.id == libro_id).first()
    if not libro:
        raise HTTPException(status_code=404, detail=f"Libro con ID {libro_id} no encontrado")

    for clave, valor in datos.model_dump(exclude_unset=True).items():
        setattr(libro, clave, valor)

    db.commit()
    db.refresh(libro)
    return libro

# 5. Eliminar un libro
@router.delete(
    "/{libro_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un libro",
    responses={404: {"description": "Libro no encontrado"}}
)
def eliminar_libro(
    libro_id: int = Path(..., ge=1, example=1),
    db: Session = Depends(get_db)
):
    libro = db.query(LibroDB).filter(LibroDB.id == libro_id).first()
    if not libro:
        raise HTTPException(status_code=404, detail=f"Libro con ID {libro_id} no encontrado")

    db.delete(libro)
    db.commit()
    return None