"""Small HTTP client for the Lab 12 Spring Boot API."""
from __future__ import annotations

import requests


class GradebookApiClient:
    def __init__(self, base_url: str = "http://127.0.0.1:8080", timeout: float = 5.0):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _request(self, method: str, path: str, payload: dict | None = None):
        try:
            response = requests.request(
                method, self.base_url + path, json=payload, timeout=self.timeout
            )
        except requests.RequestException as exc:
            return {"error": f"GradeBook API is unavailable: {exc}"}, 503
        try:
            data = response.json()
        except ValueError:
            data = {"error": "GradeBook API returned an invalid response"}
        return data, response.status_code

    def record_score(self, student_id: str, payload: dict):
        return self._request("POST", f"/students/{student_id}/scores", payload)
