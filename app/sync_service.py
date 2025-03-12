"""Core file synchronization logic."""
import os
import hashlib
import shutil
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class SyncService:
    def __init__(self, base_dir="/var/cloudsync/storage"):
        self.base_dir = base_dir
        os.makedirs(base_dir, exist_ok=True)

    def calculate_checksum(self, filepath: str) -> str:
        sha256 = hashlib.sha256()
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                sha256.update(chunk)
        return sha256.hexdigest()

    def sync_file(self, source: str, dest: str) -> dict:
        if not os.path.exists(source):
            raise FileNotFoundError(f"Source not found: {source}")

        checksum = self.calculate_checksum(source)
        dest_path = os.path.join(self.base_dir, dest)
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
        shutil.copy2(source, dest_path)

        logger.info("Synced %s -> %s (checksum: %s)", source, dest, checksum[:12])
        return {
            "source": source,
            "destination": dest_path,
            "checksum": checksum,
            "synced_at": datetime.utcnow().isoformat(),
        }

    def list_files(self, directory: str = "") -> list:
        target = os.path.join(self.base_dir, directory)
        if not os.path.isdir(target):
            return []
        return [
            {"name": f, "size": os.path.getsize(os.path.join(target, f))}
            for f in os.listdir(target)
            if os.path.isfile(os.path.join(target, f))
        ]
