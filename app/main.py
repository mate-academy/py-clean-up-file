import os
from types import TracebackType
from typing import Self


class CleanUpFile:
    def __init__(self, filename: str | os.PathLike[str]) -> None:
        self.filename = filename

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        try:
            os.remove(self.filename)
        except FileNotFoundError:
            pass
