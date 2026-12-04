import logging


class HealthCheckFilter(logging.Filter):
    def filter(self, record):
        message = record.getMessage()

        return not any(
            path in message
            for path in ("/health/live/", "/health/ready/")
        )
