from sqlalchemy import Boolean, Column, Integer, String
from app.database import Base

class LibroDB(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(150), nullable=False)
    autor = Column(String(100), nullable=False)
    anio_publicacion = Column(Integer, nullable=False)
    genero = Column(String(50), default="General", nullable=False)
    disponible = Column(Boolean, default=True, nullable=False)