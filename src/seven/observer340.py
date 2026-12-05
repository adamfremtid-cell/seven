"""Model-independent observation of Python source; never executes input."""
from dataclasses import asdict, dataclass
from hashlib import sha256
from time import perf_counter_ns
from . import __version__
from .ultra_eye import detect

@dataclass(frozen=True)
class Observation:
    source_sha256: str
    tool_version: str
    elapsed_ns: int
    findings: tuple
    verification: str = "UNKNOWN"

    def to_dict(self):
        return asdict(self)

def observe(source: str) -> Observation:
    digest = sha256(source.encode("utf-8")).hexdigest()
    start = perf_counter_ns()
    findings = tuple(detect(source))
    elapsed = perf_counter_ns() - start
    return Observation(digest, __version__, elapsed, findings)
