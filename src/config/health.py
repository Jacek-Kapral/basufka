from django.core.cache import cache
from django.db import connection
from django.http import HttpResponse, JsonResponse


def health_live(request):
    return HttpResponse("OK", content_type="text/plain")


def health_ready(request):
    checks = {
        "database": False,
        "cache": False,
    }

    try:
        connection.ensure_connection()
        checks["database"] = True
    except Exception:
        pass

    try:
        cache.set("health_check", "OK", timeout=10)
        checks["cache"] = cache.get("health_check") == "OK"
    except Exception:
        pass

    status = 200 if all(checks.values()) else 503

    return JsonResponse(
        {
            "status": "ready" if status == 200 else "not_ready",
            "checks": checks,
        },
        status=status,
    )
