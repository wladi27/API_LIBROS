from typing import List, Optional
from fastapi import FastAPI, Path, Query, status
from pydantic import BaseModel, Field

app = FastAPI()

# Base de datos simulada en memoria
INVENTARIO = [
    {"id": 1, "nombre": "Teclado Mecánico", "categoria": "perifericos", "precio": 79.99},
    {"id": 2, "nombre": "Monitor 4K", "categoria": "pantallas", "precio": 299.99},
    {"id": 3, "nombre": "Ratón Inalámbrico", "categoria": "perifericos", "precio": 39.50},
    {"id": 4, "nombre": "Auriculares USB", "categoria": "audio", "precio": 54.00},
]

# 1. Path Parameter: Identifica un producto por su identificador único (ID)
@app.get(
    "/productos/{producto_id}",
    summary="Obtener producto por ID",
    description="Busca y retorna un producto específico a partir de su identificador numérico único.",
    response_description="Detalles del producto encontrado"
)
def obtener_producto(
    producto_id: int = Path(..., description="ID numérico único del producto a consultar", ge=1, example=2)
):
    for item in INVENTARIO:
        if item["id"] == producto_id:
            return {"resultado": item}
    return {"error": "Producto no encontrado"}

# 2. Query Parameters: Parámetros opcionales y paginación
@app.get(
    "/productos",
    summary="Listar y filtrar productos",
    description="Retorna una lista paginada de productos con la opción de filtrar por categoría.",
    response_description="Lista de productos filtrados o paginados"
)
def listar_productos(
    categoria: Optional[str] = Query(default=None, description="Filtrar por categoría exacta (ej. perifericos, pantallas)", example="perifericos"),
    limite: int = Query(default=10, ge=1, le=50, description="Cantidad máxima de productos a devolver en el resultado", example=10)
):
    resultados = INVENTARIO
    
    # Filtrar por categoría si el cliente la proporcionó en la consulta
    if categoria:
        resultados = [p for p in resultados if p["categoria"].lower() == categoria.lower()]
    
    # Aplicar límite de elementos a retornar
    return resultados[:limite]
    
# Definición del esquema de entrada con reglas de validación explícitas y ejemplo para Swagger
class ProductoCreacion(BaseModel):
    nombre: str = Field(
        min_length=3,
        max_length=60,
        description="Nombre comercial del producto. Debe contener entre 3 y 60 caracteres."
    )
    precio: float = Field(
        gt=0.0,
        description="Precio unitario en moneda local. Debe ser mayor estricto a 0."
    )
    descripcion: Optional[str] = Field(
        default=None,
        max_length=250,
        description="Descripción detallada opcional del artículo."
    )
    disponible: bool = Field(
        default=True,
        description="Indica si el producto se encuentra listo para la venta."
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "nombre": "Teclado Ergonómico Pro",
                "precio": 89.99,
                "descripcion": "Teclado mecánico inalámbrico con switches táctiles silenciosos.",
                "disponible": True
            }
        }
    }

@app.post(
    "/productos",
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo producto",
    description="Recibe los datos validados del producto, asigna un identificador único y lo almacena.",
    response_description="Confirmación y datos del producto creado"
)
def crear_producto(producto: ProductoCreacion):
    # En este punto los datos ya pasaron por todas las validaciones
    datos_recibidos = producto.model_dump()
    datos_recibidos["id"] = 99  # Identificador simulado
    
    return {
        "mensaje": "Producto validado y creado con éxito.",
        "producto": datos_recibidos
    }
