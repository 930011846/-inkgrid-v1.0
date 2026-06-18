import pytest
from pathlib import Path

@pytest.fixture
def resources_dir():
    return Path(__file__).parent.parent / "resources"

@pytest.fixture
def rules_dir(resources_dir):
    return resources_dir / "rules"
