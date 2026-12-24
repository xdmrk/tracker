""" Schemas Pydactic para el dominio de usuario
Define los modelos de entrada (registro) y salida(respuesta) para el recurso Usuario."""
from pydantic import BaseModel, Field, EmailStr


# Schema de entrada: lo que el cliente envía al registrarse
class UserCreate(BaseModel):
    """Schema para el registro de un nuevo usuario"""
    nombre: str = Field(..., min_length=2, max_length=150)
    # Email validado automáticamente por Pydantic
    email: EmailStr
    password: str =Field(..., min_length=8)

# Schema de salida: lo que la API devuelve al cliente
# No incluye password (encapsulamiento: no exponer datos sensibles)
class UserResponse(BaseModel):
    """Schema de respuestas de usuraio. No expone datos sensibles"""
    id_usuario: int
    nombre: str
    email: EmailStr