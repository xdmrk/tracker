"""Tests unitarios ára los schemas de usuario"""
import pytest
from pydantic import ValidationError
from app.users.schemas import UserCreate, UserResponse


# Caso feliz: datos válidos crean el usuario correctamente
def test_user_create_valido():
    """Un usuario con datos validos se crea correctamente"""
    user = UserCreate(
        nombre="Pedro",
        email="pedro354@example.com",
        password="contraseña1234",
    )
    # Verificamos que los atributos coinciden con lo enviado
    assert user.nombre == "Pedro"
    assert user.email == "pedro354@example.com"

# Caso inválido: email sin formato correcto debe lanzar ValidationError
def test_user_create_email_invalido():
    """Un email con formato invalido laza ValidationError"""
    # pytest.raises captura la excepción y el test pasa si se lanza
    with pytest.raises(ValidationError):
        UserCreate(nombre="Pedro", email="0000", password="contraseña1234")

# Caso inválido: contraseña demasiado corta debe lanzar ValidationError
def test_user_create_password_corta():
    """Una contraseña de menos de 8 caracteres: ValidationError."""
    with pytest.raises(ValidationError):
        UserCreate(nombre="Pedro", email="pedro354@example.com", password="1234")

# Verifica que UserResponse NO tiene el campo password (no lo expone)
def test_user_response_no_expone_password():
    """UserResponse no debe tener campo password"""
    # model_fields contiene los campos declarados en el schema
    assert "password" not in UserResponse.model_fields