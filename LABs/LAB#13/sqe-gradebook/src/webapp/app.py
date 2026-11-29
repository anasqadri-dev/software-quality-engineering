"""Flask UI for the Lab 12 GradeBook REST API."""
from __future__ import annotations
import os
import time
import requests
from flask import Flask, jsonify, render_template, request


def create_app(api_base_url: str | None = None) -> Flask:
    app = Flask(__name__, template_folder="templates")
    app.config["API_BASE_URL"] = (api_base_url or os.getenv(
        "GRADEBOOK_API_BASE_URL", "http://127.0.0.1:8080"
    )).rstrip("/")

    @app.get("/")
    def index():
        return render_template(
            "index.html",
            api_base_url=app.config["API_BASE_URL"],
            use_delay_proxy=os.getenv("UI_TEST_USE_DELAY_PROXY", "false").lower() == "true",
        )

    @app.get("/health")
    def health():
        return jsonify({"status": "ok", "apiBaseUrl": app.config["API_BASE_URL"]})

    # Local-only Lab 13 latency hook. It forwards to the unchanged Lab 12 API.
    @app.post("/ui-test/proxy/students/<student_id>/scores")
    def delayed_score_proxy(student_id: str):
        delay = float(os.getenv("UI_TEST_DELAY_SECONDS", "1"))
        time.sleep(max(0.0, delay))
        try:
            response = requests.post(
                f"{app.config['API_BASE_URL']}/students/{student_id}/scores",
                json=request.get_json(silent=True) or {},
                timeout=10,
            )
            return response.content, response.status_code, {
                "Content-Type": response.headers.get("Content-Type", "application/json")
            }
        except requests.RequestException as exc:
            return jsonify({"error": f"GradeBook API unavailable: {exc}"}), 503

    return app


if __name__ == "__main__":
    create_app().run(
        host="127.0.0.1", port=int(os.getenv("FLASK_PORT", "5000")), debug=False
    )
