# this is our data model contract for what we are storing. Changes here should be minimal.
from datetime import datetime
import pydantic


class Sample(pydantic.BaseModel):
    # run identity
    model_name: str
    backend: str
    chip: str
    unified_memory_gb: float
    timestamp: datetime

    # metrics
    gpu_util_pct: float
    ane_power_mw: float
    cpu_util_pct: float
    tokens_per_sec: float | None = (
        None  # unknown until inference run completes; set by runner after the fact
    )
    duration_sec: float
