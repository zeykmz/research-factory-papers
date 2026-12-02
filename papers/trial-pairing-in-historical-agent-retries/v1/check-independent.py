"""Offline reproduction of the first answer and the controlled independent run."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(Path(path).read_bytes())


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def compute(*options):
    raw = subprocess.check_output([
        sys.executable, "-I", "-B", "-X", "utf8", "independent/recompute.py", "blind/packet.json", *options,
    ], timeout=120)
    return json.loads(raw)


def equal(a, b):
    return json.dumps(a, sort_keys=True, allow_nan=False) == json.dumps(b, sort_keys=True, allow_nan=False)


def main():
    receipt = read("independent/transcript.json")
    require(receipt["command"] == "python -I -B independent/recompute.py blind/packet.json --controls",
            "unexpected independent execution command")
    require(digest("independent/recompute.py") == receipt["implementation_sha256"], "changed implementation")
    require(digest("blind/packet.json") == receipt["packet_sha256"], "changed question")
    require([digest(p) for p in read("blind/packet.json")["inputs"]] == receipt["inputs_sha256"], "changed inputs")
    require(digest("independent/first.json") == "98d7becf889a2250ee7c090fffd1d3f197ef59965f2c8e7514557d081ee0be50",
            "changed first answer")
    require(receipt["stdout"] == "independent/stdout.json", "unexpected stdout file")
    first = read("independent/first.json")
    recorded = read("independent/stdout.json")
    require(equal(compute(), first), "default invocation differs from the frozen independent answer")
    require(equal(compute("--controls"), recorded), "controls invocation differs from the registered stdout")
    require(equal(recorded["results"], first), "controlled run changed the primary answer")
    require(equal(recorded, {k: receipt[k] for k in ("results", "negative_controls")}),
            "transcript differs from registered output")
    print("Independent first answer and registered controlled stdout match both original invocations.")
    require(sorted(c["case"] for c in recorded["negative_controls"]) == ["airline", "retail"],
            "unexpected controlled relabeling roster")
    print("Replayed two controlled relabelings across airline and retail.")


if __name__ == "__main__":
    main()
