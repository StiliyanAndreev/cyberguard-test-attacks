"""Centralized logging configuration."""
import logging
import logging.handlers
import os

def setup_logging(log_level: str = "INFO"):
    """Configure application logging with rotation."""
    log_dir = os.getenv("LOG_DIR", "/var/log/cloudsync")
    os.makedirs(log_dir, exist_ok=True)

    formatter = logging.Formatter(
        "%(asctime)s | %(name)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Console handler
    console = logging.StreamHandler()
    console.setLevel(getattr(logging, log_level))
    console.setFormatter(formatter)

    # Rotating file handler — 10MB per file, keep 5 backups
    file_handler = logging.handlers.RotatingFileHandler(
        os.path.join(log_dir, "app.log"),
        maxBytes=10 * 1024 * 1024,
        backupCount=5,
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    root = logging.getLogger()
    root.setLevel(logging.DEBUG)
    root.addHandler(console)
    root.addHandler(file_handler)

    return root
