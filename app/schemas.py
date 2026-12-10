from typing import Optional
from pydantic import BaseModel, Field

class LibroBase(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=150, description="Título del libro")
    autor: str = Field(..., min_length=2, max_length=100, description="Nombre del autor")
    anio_publicacion: int = Field(..., ge=1000, le=2026, description="Año de publicación")
    genero: str = Field(default="General", max_length=50, description="Género literario")

class LibroCreate(LibroBase):
    model_config = {
        "json_schema_extra": {
            "example": {
                "titulo": "Cien años de soledad",
                "autor": "Gabriel García Márquez",
                "anio_publicacion": 1967,
                "genero": "Realismo mágico"
            }
        }
    }

class LibroUpdate(BaseModel):
    titulo: Optional[str] = Field(default=None, min_length=1, max_length=150)
    autor: Optional[str] = Field(default=None, min_length=2, max_length=100)
    anio_publicacion: Optional[int] = Field(default=None, ge=1000, le=2026)
    genero: Optional[str] = Field(default=None, max_length=50)
    disponible: Optional[bool] = Field(default=None)

    model_config = {
        "json_schema_extra": {
            "example": {
                "disponible": False,
                "genero": "Clásico latinoamericano"
            }
        }
    }

class LibroResponse(LibroBase):
    id: int
    disponible: bool

    model_config = {
        "from_attributes": True,
        "json_schema_extra": {
            "example": {
                "id": 1,
                "titulo": "Cien años de soledad",
                "autor": "Gabriel García Márquez",
                "anio_publicacion": 1967,
                "genero": "Realismo mágico",
                "disponible": True
            }
        }
    }