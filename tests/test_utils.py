import pytest

from app.utils import calcular_iva


def test_calcular_iva_ok():
    assert calcular_iva(100) == 19.0


def test_calcular_iva_con_tasa_personalizada():
    assert calcular_iva(200, 0.10) == 20.0


def test_calcular_iva_valor_negativo_lanza_error():
    with pytest.raises(ValueError):
        calcular_iva(-1)

