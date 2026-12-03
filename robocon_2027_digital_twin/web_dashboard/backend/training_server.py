"""Zero-dependency Python stdlib HTTP/JSON backend & lightweight HTML UI for MUSTIKA Training Dashboard."""

from http.server import BaseHTTPRequestHandler
import json
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parents[2]
_TR_DIR = _ROOT / "src" / "mustika_training"
if str(_TR_DIR) not in sys.path:
    sys.path.insert(0, str(_TR_DIR))

from mustika_training.training_manager import TrainingManager

_INDEX_HTML = _ROOT / "web_dashboard" / "frontend" / "index.html"


def create_app_handler(manager: TrainingManager):
    class TrainingHandler(BaseHTTPRequestHandler):
        def _send_json(self, payload: object, code: int = 200) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:  # noqa: N802
            if self.path == "/" and _INDEX_HTML.exists():
                html = _INDEX_HTML.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(html)))
                self.end_headers()
                self.wfile.write(html)
            elif self.path == "/api/status":
                self._send_json({
                    "release_version": "0.12.0-rc1",
                    "system_health": "HEALTHY",
                    "safety_authority": "CP7_AUTHORITATIVE",
                    "official_scoring_status": "OFFICIAL SCORING UNAVAILABLE",
                    "modules_count": len(manager.modules.all_modules()),
                    "exercises_count": len(manager.exercises.all_exercises()),
                    "sessions_count": len(manager.history.list_sessions()),
                    "colcon_status": "BLOCKED",
                    "level_c_status": "NOT PERFORMED",
                })
            elif self.path == "/api/modules":
                self._send_json([{"module_id": m.module_id, "title": m.title} for m in manager.modules.all_modules()])
            elif self.path == "/api/exercises":
                self._send_json([{"exercise_id": e.exercise_id, "module_id": e.module_id, "title": e.title} for e in manager.exercises.all_exercises()])
            elif self.path == "/api/sessions":
                self._send_json(manager.history.list_sessions())
            else:
                self._send_json({"error": "Not found"}, code=404)

    return TrainingHandler
