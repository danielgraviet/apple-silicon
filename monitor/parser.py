# parses raw plist bytes from powermetrics and returns a Sample.
# tokens_per_sec is not available during parsing — it's only known once the full inference run
# completes (total tokens / total time). It defaults to None and is set by the runner afterward.
import plistlib
from datetime import datetime, timezone

from . import models


def parse(plist_bytes: bytes, model_name: str, backend: str, chip: str,
          unified_memory_gb: float) -> models.Sample:
    data = plistlib.loads(plist_bytes)

    # elapsed_ns is reported in nanoseconds
    duration_sec = data['elapsed_ns'] / 1e9

    # GPU: powermetrics gives idle ratio; invert to get utilization
    gpu_idle = data.get('gpu', {}).get('idle_ratio', 1.0)
    gpu_util_pct = (1.0 - gpu_idle) * 100

    # CPU: average idle ratio across all clusters (E + P cores), then invert
    clusters = data.get('processor', {}).get('clusters', [])
    cpu_idle = sum(c['idle_ratio'] for c in clusters) / len(clusters) if clusters else 1.0
    cpu_util_pct = (1.0 - cpu_idle) * 100

    # ANE power is reported in mW under processor
    ane_power_mw = data.get('processor', {}).get('ane_power', 0.0)

    return models.Sample(
        model_name=model_name,
        backend=backend,
        chip=chip,
        unified_memory_gb=unified_memory_gb,
        timestamp=datetime.now(timezone.utc),
        gpu_util_pct=gpu_util_pct,
        ane_power_mw=ane_power_mw,
        cpu_util_pct=cpu_util_pct,
        duration_sec=duration_sec,
        # tokens_per_sec left as None; runner sets it after inference completes
    )
