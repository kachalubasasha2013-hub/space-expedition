from functools import wraps
import time


def log_action(label: str = "ACTION"):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            print(f"[LOG] Starting {func.__name__} ({label})...")
            result = func(*args, **kwargs)
            print(f"[LOG] Finished {func.__name__} ({label}).")
            return result
        return wrapper
    return decorator


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[TIMER] Function: {func.__name__}")
        print(f"[TIMER] Execution time: {elapsed:.4f} seconds")
        return result
    return wrapper
# Decorators module verified
