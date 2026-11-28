import os
from typing import Any


class CleanUpFile:
    """Menadżer kontekstu usuwa plik po wyjsciu z programu"""

    def __init__(self, filename: str) -> None:
        self.filename = filename

    def __enter__(self) -> Any:
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        if os.path.exists(self.filename):
            os.remove(self.filename)
