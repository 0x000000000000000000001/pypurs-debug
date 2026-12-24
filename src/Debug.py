# pypurs: raw
import time


def _trace(x, k):
    print(x, flush=True)
    return k(None)


def _spy(tag, x):
    print(f"{tag}: {x}", flush=True)
    return x


def _debugger(f):
    return f(None)


def _traceTime(name, f):
    start = time.perf_counter()
    res = f(None)
    ms = (time.perf_counter() - start) * 1000.0
    print(f"{name} took {ms:.3f}ms", flush=True)
    return res
