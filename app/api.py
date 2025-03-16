"""REST API endpoints for CloudSync."""
from flask import Blueprint, request, jsonify, session
from app.auth import login_required
from app.sync_service import SyncService

api = Blueprint("api", __name__, url_prefix="/api/v1")
sync = SyncService()

@api.route("/files", methods=["GET"])
@login_required
def list_files():
    directory = request.args.get("dir", "")
    files = sync.list_files(directory)
    return jsonify({"files": files})

@api.route("/sync", methods=["POST"])
@login_required
def start_sync():
    data = request.get_json()
    source = data.get("source")
    dest = data.get("destination")
    if not source or not dest:
        return jsonify({"error": "source and destination required"}), 400
    result = sync.sync_file(source, dest)
    return jsonify(result)

@api.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy", "version": "1.2.0"})
