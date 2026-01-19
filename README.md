
# Guía paso a paso: pruebas unitarias en Python (backend) con pytest

## * ¿Qué son las pruebas unitarias?

Una prueba unitaria valida que una pieza pequeña del código (una función o método) se comporte como esperamos.

- Prueba una unidad aislada (no todo el sistema).
- Debe ser rápida.
- Debe ser repetible.
- Debe fallar si el comportamiento cambia o hay un bug.

Ejemplo sencillo:
Si tienes una función `sumar(a, b)`, una prueba unitaria verifica que `sumar(2, 3) == 5`.

## * ¿Para qué sirven en un backend?

En backend ayudan a:

- Detectar bugs antes de desplegar.
- Evitar romper funcionalidades cuando haces cambios (regresiones).
- Validar reglas de negocio (cálculos, validaciones, transformaciones).
- Dar confianza para refactorizar.

## * Librería recomendada en Python

pytest (la más usada)

Ventajas:

- Sintaxis simple.
- Mensajes de error claros.
- Fixtures (setup/teardown).
- Muy buena integración con mock.

Instalación:

```bash
pip install -r requirements.txt
```

## * Estructura típica de proyecto con tests

```
mi_backend/
  app/
    __init__.py
    services.py
    utils.py
  tests/
    test_services.py
    test_utils.py
  requirements.txt
```

Regla común:

- Todo test empieza con test_
- Archivos: test_algo.py
- Funciones: def test_algo():

### COMANDOS PARA EJECUTAR LAS PRUEBAS

Opcional (recomendado): crear y activar entorno virtual (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Ejecutar todos los tests:

```bash
pytest
```

Ver más detalle:

```bash
pytest -v
```

Ejecutar un archivo:

```bash
pytest tests/test_utils.py
```

Ejecutar un test por nombre:

```bash
pytest -k "test_calcular_iva_ok"
```

Parar en el primer fallo:

```bash
pytest -x
```

Ver print/logs (no capturar salida):

```bash
pytest -s
```

Cobertura del código (coverage):

```bash
pytest --cov=app --cov-report=term-missing
```

## * Ejemplo 1 (básico): probar una función pura

Paso 1: crea el código a probar

app/utils.py

```python
def calcular_iva(valor: float, tasa: float = 0.19) -> float:
    if valor < 0:
        raise ValueError("El valor no puede ser negativo")
    return round(valor * tasa, 2)
```

Paso 2: crea el test

tests/test_utils.py

```python
import pytest
from app.utils import calcular_iva

def test_calcular_iva_ok():
    assert calcular_iva(100) == 19.0

def test_calcular_iva_con_tasa_personalizada():
    assert calcular_iva(200, 0.10) == 20.0

def test_calcular_iva_valor_negativo_lanza_error():
    with pytest.raises(ValueError):
        calcular_iva(-1)
```

Paso 3: ejecuta los tests

```bash
pytest
```

## * Ejemplo 2 (backend real): testear un service sin llamar APIs reales (mock)

Paso 1: código del service

app/services.py

```python
import requests

def obtener_usuario(user_id: str) -> dict:
    url = f"https://api.ejemplo.com/users/{user_id}"
    resp = requests.get(url, timeout=5)
    resp.raise_for_status()
    return resp.json()
```

Paso 2: test con mock (sin llamar la API real)

tests/test_services.py

```python
from unittest.mock import patch, Mock
from app.services import obtener_usuario

@patch("app.services.requests.get")
def test_obtener_usuario_ok(mock_get):
    fake_response = Mock()
    fake_response.json.return_value = {"id": "123", "name": "Ana"}
    fake_response.raise_for_status.return_value = None

    mock_get.return_value = fake_response

    result = obtener_usuario("123")

    assert result["id"] == "123"
    assert result["name"] == "Ana"

    mock_get.assert_called_once()
```

## * Ejemplo 3: fixtures (cuando necesitas preparar datos para muchos tests)

tests/conftest.py

```python
import pytest

@pytest.fixture
def user_data():
    return {"id": "999", "name": "Mave"}
```

tests/test_algo.py

```python
def test_user_name(user_data):
    assert user_data["name"] == "Mave"
```

## * Buenas prácticas rápidas

- 1 test = 1 comportamiento.
- Nombres descriptivos.
- Evitar dependencias externas: usar mock para HTTP/DB/Blob.
- Tests rápidos.
