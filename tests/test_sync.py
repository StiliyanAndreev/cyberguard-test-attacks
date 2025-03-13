"""Tests for the sync service."""
import os
import tempfile
import pytest
from app.sync_service import SyncService

def test_checksum_consistency():
    svc = SyncService(tempfile.mkdtemp())
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".txt")
    tmp.write(b"test data for checksum")
    tmp.close()
    c1 = svc.calculate_checksum(tmp.name)
    c2 = svc.calculate_checksum(tmp.name)
    assert c1 == c2
    os.unlink(tmp.name)

def test_sync_creates_file():
    svc = SyncService(tempfile.mkdtemp())
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".txt")
    tmp.write(b"sync me")
    tmp.close()
    result = svc.sync_file(tmp.name, "backup/test.txt")
    assert os.path.exists(result["destination"])
    os.unlink(tmp.name)
