import pytest

from mathkit import catalog


@pytest.fixture
def schwartz1() -> catalog.Volume:
    return catalog.volume("schwartz-1")


def requires_pdf(volume_id: str):
    """PDF є лише локально; у CI такі тести пропускаються."""
    return pytest.mark.skipif(
        not catalog.volume(volume_id).available, reason=f"немає PDF {volume_id} (книги не в git)"
    )
