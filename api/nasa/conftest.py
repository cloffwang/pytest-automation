import os
import pytest
import re

@pytest.fixture
def api_base_url():
    return "https://api.nasa.gov"

@pytest.fixture
def nasa_api_key():
    key = os.environ.get("NASA_API_KEY")
    if not key:
        key="DEMO_KEY"
    return key

@pytest.fixture
def sanitize_api_key():
    def _sanitize(source_text: str, key: str) -> str:
        return re.sub(
            rf"api_key={re.escape(key)}",
            "api_key=MASKED_KEY",
            source_text
        )

    return _sanitize
