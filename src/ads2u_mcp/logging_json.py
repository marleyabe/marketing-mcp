import json
import logging
import sys
from datetime import datetime, timezone


class JsonFormatter(logging.Formatter):
    """logging.Formatter that emits one JSON object per line with extra_fields merged in."""

    def format(self, record: logging.LogRecord) -> str:
        """Render a LogRecord as a single-line JSON document.

        Example:
            logger.info("http", extra={"extra_fields": {"status": 200}})
        """
        payload: dict[str, object] = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "msg": record.getMessage(),
        }
        for key, value in getattr(record, "extra_fields", {}).items():
            payload[key] = value
        if record.exc_info:
            payload["exc"] = self.formatException(record.exc_info)
        return json.dumps(payload, default=str)


def configure_logging(level: str) -> None:
    """Replace root handlers with a stderr JSON handler at the given level.

    Example:
        configure_logging("INFO")
    """
    handler = logging.StreamHandler(sys.stderr)
    handler.setFormatter(JsonFormatter())
    root = logging.getLogger()
    root.handlers = [handler]
    root.setLevel(level.upper())
