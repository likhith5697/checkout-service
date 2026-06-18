import logging
import json
import uuid
from datetime import datetime, timezone


class StructuredLogger:
    def __init__(self, name: str):
        self.logger = logging.getLogger(name)
        self.service = "checkout-service"
        self.environment = "production"

    def _log(self, level: str, message: str,
              **kwargs):
        trace_id = kwargs.pop(
            'trace_id', str(uuid.uuid4()))
        log_entry = {
            "timestamp": datetime.now(
                timezone.utc).isoformat(),
            "level": level,
            "service": self.service,
            "environment": self.environment,
            "message": message,
            "trace_id": trace_id,
            **kwargs
        }
        print(json.dumps(log_entry))

    def info(self, msg, **kw):
        self._log("INFO", msg, **kw)

    def warning(self, msg, **kw):
        self._log("WARNING", msg, **kw)

    def error(self, msg, **kw):
        self._log("ERROR", msg, **kw)


logger = StructuredLogger("checkout-service")
