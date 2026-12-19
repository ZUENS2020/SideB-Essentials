"""Validate the default set against a reviewed, immutable registry commit."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

MANIFEST = Path("essentials-2.1.json")


def fetch(commit, name):
    if not re.fullmatch("[a-f0-9]{40}", commit):
        raise ValueError("expected a full Git commit")
    return subprocess.check_output(["curl", "-qfsS", "--retry", "2", "--max-time", "45",
        "--max-filesize", "2097152",
        f"https://raw.githubusercontent.com/ZUENS2020/SideB-Plugins/{commit}/{name}"])

if __name__ == "__main__":
    lock = json.loads(MANIFEST.read_bytes())
    platform = sys.argv[1]
    pins = lock["targets"][platform]
    if set(pins) != {"lyrics", "javascript", "translation"} or lock["schema"] != 1:
        raise ValueError("unexpected bundle")
    index = json.loads(fetch(lock["registry"], "index.json"))
    out = Path("Plugins")
    out.mkdir(exist_ok=True)
    import io, zipfile
    for key, pin in pins.items():
        item, = [e for e in index["packages"] if e["id"] == key and
                 all(e[k] == pin[k] for k in ("version","revision","repository","commit","path","sha256"))]
        if pin["repository"] != "ZUENS2020/SideB-Official-Plugins" or not re.fullmatch("[0-9a-f]{40}",pin["commit"]):
            raise ValueError("invalid origin")
        url = f"https://raw.githubusercontent.com/{pin['repository']}/{pin['commit']}/{pin['path']}"
        data = subprocess.check_output(["curl","-qfsS","--max-time","45","--retry","2","--max-filesize","33554432",url])
        if hashlib.sha256(data).hexdigest() != pin["sha256"]:
            raise ValueError("digest mismatch")
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            raw = z.read("plugin.json")
            meta = json.loads(raw)
            if meta.get("api") != 2 or raw.decode() != item["manifest"] or meta["id"] != key or meta.get("platforms") != [platform]:
                raise ValueError("invalid metadata")
            worker = "worker.exe" if platform.startswith("windows-") else "worker"
            if meta["kind"] != key or not meta.get("signature"):
                raise ValueError("expected a signed native plugin")
            if key == "javascript" and meta.get("session_protocol") != 1:
                raise ValueError("missing JavaScript session protocol")
            if sorted(z.namelist()) != sorted(["plugin.json", worker]) or hashlib.sha256(z.read(worker)).hexdigest() != meta["files"][worker]:
                raise ValueError("unexpected worker")
        (out / (key+".sbp")).write_bytes(data)
        print(platform, key, pin["version"], pin["commit"])
