import os
from types import TracebackType


class CleanUpFile:
    # Store the target filename when the context manager is instantiated
    def __init__(self, filename: str) -> None:
        self.filename = filename

    # Required protocol method for entering the `with` block.
    # Returning self allows optional with CleanUpFile(...) as cleaner: syntax
    def __enter__(self) -> "CleanUpFile":
        return self

    # Required protocol method triggered upon exiting the with block.
    # Python always passes 3 exception arguments to `__exit__`
    # (all `None` if no error occurred).
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None
    ) -> None:
        # Safety check: "remove the file if it exists".
        # Checking os.path.exists() prevents a FileNotFoundError if the code
        # inside the `with` block never actually created the file (or already
        # deleted it).
        if os.path.exists(self.filename):
            os.remove(self.filename)
