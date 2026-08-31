import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


def configure_logging(log_file: str = "logs/mult-agent.log", level: int = logging.INFO):
    """Configure root logging to write to console and a rotating file.

    Args:
        log_file: Path to the log file. Parent directories will be created.
        level: Logging level.
    """
    log_path = Path(log_file)
    if not log_path.parent.exists():
        log_path.parent.mkdir(parents=True, exist_ok=True)

    root = logging.getLogger()
    root.setLevel(level)

    # If handlers already configured, don't add duplicates
    has_file_handler = any(isinstance(h, RotatingFileHandler) for h in root.handlers)
    if has_file_handler:
        return

    fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")

    fh = RotatingFileHandler(log_path, maxBytes=5 * 1024 * 1024, backupCount=3)
    fh.setLevel(level)
    fh.setFormatter(fmt)

    sh = logging.StreamHandler()
    sh.setLevel(level)
    sh.setFormatter(fmt)

    root.addHandler(fh)
    root.addHandler(sh)
