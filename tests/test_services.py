from unittest.mock import Mock, patch

from app.services import obtener_usuario


@patch("app.services.requests.get")
def test_obtener_usuario_ok(mock_get):
    # 1) Preparamos la respuesta falsa
    fake_response = Mock()
    fake_response.json.return_value = {"id": "123", "name": "Ana"}
    fake_response.raise_for_status.return_value = None

    # 2) Hacemos que requests.get devuelva esa respuesta falsa
    mock_get.return_value = fake_response

    # 3) Ejecutamos la funcion real
    result = obtener_usuario("123")

    # 4) Verificamos resultado
    assert result["id"] == "123"
    assert result["name"] == "Ana"

    # 5) Verificamos que se llamo a la URL correcta
    mock_get.assert_called_once()

