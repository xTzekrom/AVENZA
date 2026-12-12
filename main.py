import os
from datetime import datetime, timezone
from flask import Flask, render_template, jsonify, request

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Disable default static_folder serving so source files (main.py, ai_engine.py,
# README.md, requirements.txt) in BASE_DIR are never exposed over public URLs.
app = Flask(
    __name__,
    template_folder=BASE_DIR,
    static_folder=None,
)

env_mode = os.environ.get("AVENZA_ENV", "demo").strip().lower() or "demo"
is_production = env_mode in ("production", "prod")

secret_key = os.environ.get("AVENZA_SECRET_KEY", "").strip()
if not secret_key:
    if is_production:
        raise RuntimeError(
            "AVENZA_SECRET_KEY must be set in production mode (AVENZA_ENV=production)."
        )
    secret_key = "dev-only-insecure-local-key"

app.config["SECRET_KEY"] = secret_key
app.config["ENV_MODE"] = env_mode
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = is_production


@app.route("/")
def index():
    """Render the self-contained AVENZA frontend application."""
    return render_template(
        "index.html",
        env_mode=app.config["ENV_MODE"],
        demo_mode=True,
    )


@app.route("/health")
def health_check():
    """Health-check endpoint for deployment platforms and monitors."""
    return jsonify({
        "status": "ok",
        "service": "avenza",
        "mode": app.config["ENV_MODE"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "database_connected": False,
        "ai_provider_connected": False,
    }), 200


@app.route("/api/v1/status")
def api_status():
    """API foundation status endpoint with honest demo/placeholder flags."""
    return jsonify({
        "app": "AVENZA",
        "version": "0.9.1-repaired",
        "demo_mode": True,
        "auth": {
            "enabled": False,
            "server_sessions_ready": False,
            "rbac_planned": True,
            "note": "Demo mode only. Real server-side authentication is not enabled."
        },
        "database": {
            "connected": False,
            "multi_tenant_isolation": "planned_backend",
            "note": "No database operations are connected yet; frontend uses local demo state."
        },
        "ai_engine": {
            "provider": "gemini_placeholder",
            "configured": bool(os.environ.get("GEMINI_API_KEY", "").strip()),
            "note": "Honest integration placeholders only; no fabricated AI outputs."
        }
    }), 200


@app.route("/api/v1/meta/demo-config")
def api_demo_config():
    """Non-secret metadata endpoint helping the frontend stay aligned with backend mode."""
    return jsonify({
        "demo_mode": True,
        "store_passwords_in_local_storage": False,
        "exposes_api_keys": False,
        "supported_roles": ["student", "educator", "coaching", "institute"],
        "placeholders": {
            "auth": "future_server_session_rbac",
            "database": "future_multi_tenant_db",
            "payments": "future_gateway_integration",
            "ai": "future_gemini_engine"
        }
    }), 200


@app.route("/api/v1/ai/health", methods=["GET", "POST"])
def ai_health_placeholder():
    """Placeholder API route for future AI engine integration."""
    payload = request.get_json(silent=True) or {}
    return jsonify({
        "status": "placeholder",
        "is_real_ai": False,
        "gemini_key_present": bool(os.environ.get("GEMINI_API_KEY", "").strip()),
        "received_keys": list(payload.keys()),
        "message": "AI engine integration is currently in placeholder mode."
    }), 200


@app.errorhandler(400)
def bad_request(error):
    if request.path.startswith("/api/"):
        return jsonify({"error": "Bad request", "message": str(error)}), 400
    return render_template("index.html", env_mode=app.config["ENV_MODE"], demo_mode=True), 400


@app.errorhandler(404)
def not_found(error):
    if request.path.startswith("/api/"):
        return jsonify({"error": "Not found", "path": request.path}), 404
    return render_template("index.html", env_mode=app.config["ENV_MODE"], demo_mode=True), 404


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({"error": "Payload too large", "limit_mb": 16}), 413


@app.errorhandler(500)
def internal_error(error):
    if request.path.startswith("/api/"):
        return jsonify({"error": "Internal server error"}), 500
    return render_template("index.html", env_mode=app.config["ENV_MODE"], demo_mode=True), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true" and not is_production
    app.run(host="0.0.0.0", port=port, debug=debug)
