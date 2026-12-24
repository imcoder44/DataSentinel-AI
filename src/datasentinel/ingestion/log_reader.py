
from pathlib import Path


def read_log_file(file_path: str | Path) -> str:
    """
    Read a log file and return its contents.

    Args:
        file_path: Path to the log file.

    Returns:
        Log contents as a string.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is empty.
        OSError: If the file cannot be read.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    content = path.read_text(encoding="utf-8").strip()

    if not content:
        raise ValueError(f"Log file is empty: {path}")

    return content
