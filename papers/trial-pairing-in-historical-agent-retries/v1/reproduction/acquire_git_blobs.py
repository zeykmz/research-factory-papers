"""Transport fallback for the frozen acquisition. No analysis or cohort changes."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import runpy
import subprocess


frozen = runpy.run_path(str(Path(__file__).with_name("finite_retry.py")))
selection = frozen["read"]("selection.json")


def acquire(item):
    endpoint = "repos/" + selection["repository"] + "/git/blobs/" + item["blob"]
    url = "https://api.github.com/" + endpoint
    for attempt in range(4):
        try:
            data = subprocess.check_output(["gh", "api", endpoint + f"?read={attempt}",
                                            "-H", "Accept: application/vnd.github.raw+json"], timeout=90)
            break
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            if attempt == 3:
                raise
    identity = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    frozen["require"]((len(data), identity) == (item["size"], item["blob"]), "blob mismatch")
    metadata = {"url": url, "sha256": hashlib.sha256(data).hexdigest(),
                "retrieved_utc": datetime.now(timezone.utc).isoformat()}
    result = frozen["project"](json.loads(data), item, metadata, selection)
    print(item["domain"], item["model"], identity, flush=True)
    return result


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=2) as workers:
        results = list(workers.map(acquire, selection["files"]))
    frozen["write_new"]("projection.json", results)
