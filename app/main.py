import os


class TracebackType(Exception):
    pass


class CleanUpFile:
    def __init__(self, filename: str) -> None:
        self.filename = filename

    def __enter__(self) -> str:
        return self

    def __exit__(
            self,
            exc_type: type | None,
            exc_value: BaseException | None,
            traceback: TracebackType | None
    ) -> None:
        if os.path.exists(self.filename):
            os.remove(self.filename)
