import pytest
from hypothesis import settings

from mathkit import catalog

# Час одного прикладу залежить від завантаження машини, а не від правильності теореми.
settings.register_profile("atlas", deadline=None)
settings.load_profile("atlas")


@pytest.fixture
def schwartz1() -> catalog.Volume:
    return catalog.volume("schwartz-1")


def requires_pdf(volume_id: str):
    """PDF є лише локально; у CI такі тести пропускаються."""
    return pytest.mark.skipif(
        not catalog.volume(volume_id).available, reason=f"немає PDF {volume_id} (книги не в git)"
    )
