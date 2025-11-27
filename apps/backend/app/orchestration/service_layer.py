import time
from functools import wraps
from typing import Callable, Any

def retry(times: int = 2, backoff: float = 0.2):
    def _decorator(fn: Callable[..., Any]):
        @wraps(fn)
        def _wrapped(*args, **kwargs):
            last = None
            for i in range(times):
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    last = e
                    time.sleep(backoff * (i + 1))
            raise last

        return _wrapped

    return _decorator
