import os
from typing import Any, Self


class CleanUpFile:
    def __init__(
        self,
        filename: str,
    ) -> None:
        self.filename = filename

    def __enter__(
        self,
    ) -> Self:
        return self

    def __exit__(
        self,
        exc_type: Any,
        exc: Any,
        tb: Any,
    ) -> None:
        try:
            os.remove(self.filename)

        except FileNotFoundError:
            return
