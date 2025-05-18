from datetime import datetime
from pathlib import Path


def sample_file(sample_type: str) -> Path:
    return Path(f"{sample_type}_sample_{datetime.now():%Y-%m-%d-%H%M%S}.pdf")
