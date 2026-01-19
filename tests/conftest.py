import pytest
import sys
from pathlib import Path


@pytest.fixture
def user_data():
    return {"id": "999", "name": "Mave"}


# Asegura que la raiz del proyecto este en sys.path para poder hacer:
#   from app.utils import ...
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

