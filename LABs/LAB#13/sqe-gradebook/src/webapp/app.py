"""Flask UI for the Lab 12 GradeBook REST API.

The API remains a separate Spring Boot service. The UI talks to it using fetch().
"""
from __future__ import annotations

import os
import time
from flask import Flask, jsonify, render_template, request

DEFAULT_API_BASE_URL = os.getenv("GRADEBOOK_API_BASE_URL", "http://127.0.0.1:8080")


def create_app(api_base_url: str | None = None, api_client=None) -> Flask:
    app = Flask(__name__, template_folder="templates")
    app.config["API_BASE_URL"] = (api_base_url or DEFAULT_API_BASE_URL).rstrip("/")
    # API client is injectable for Flask-level testing. The browser UI still uses fetch().
    app.config["API_CLIENT"] = api_client

    @app.get("/")
    def index():
        return render_template("index.html", api_base_url=app.config["API_BASE_URL"], use_delay_proxy=os.getenv("UI_TEST_USE_DELAY_PROXY", "false").lower() == "true")

    @app.get("/health")
    def health():
        return jsonify({"status": "ok", "apiBaseUrl": app.config["API_BASE_URL"]})

    # Lab 13 Task 3 test hook: delay the browser-facing score POST proxy by one second.
    # This proxy is used only when UI_TEST_DELAY_SECONDS is enabled; production default is 0.
    @app.post("/ui-test/proxy/students/<student_id>/scores")
    def delayed_score_proxy(student_id: str):
        delay = float(os.getenv("UI_TEST_DELAY_SECONDS", "0"))
        if delay > 0:
            time.sleep(delay)
        client = app.config["API_CLIENT"]
        if client is None:
            return jsonify({"error": "API proxy client is not configured"}), 503
        response = client.record_score(student_id, request.get_json(silent=True) or {})
        return jsonify(response[0]), response[1]

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=int(os.getenv("FLASK_PORT", "5000")), debug=False)
