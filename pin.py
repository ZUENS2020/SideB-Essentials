"""Generate the remote-only default set from a reviewed API 2 registry."""
import json
import re
import sys
from pathlib import Path

from verify import fetch

TARGET = "windows-x86_64"
FIELDS = ("repository", "commit", "path", "sha256", "revision", "version")


def select(commit, index):
    if index["schema"] != 2 or not re.fullmatch("[a-f0-9]{40}", commit):
        raise ValueError("invalid registry")
    pins = {}
    for key in ("javascript", "lyrics", "translation"):
        choices = []
        for item in index["packages"]:
            if item["id"] != key:
                continue
            meta = json.loads(item["manifest"])
            if meta.get("platforms") != [TARGET]:
                continue
            if (meta["api"] != 2 or not meta.get("signature") or meta["id"] != key
                    or meta["kind"] != key or meta["version"] != item["version"]
                    or item["repository"] != "ZUENS2020/SideB-Official-Plugins"):
                raise ValueError(key)
            choices.append(item)
        best = max(choices, key=lambda i: (tuple(map(int, i["version"].split("."))), i["revision"]))
        pins[key] = {field: best[field] for field in FIELDS}
    return {"schema": 1, "registry": commit, "targets": {TARGET: pins}}


if __name__ == "__main__":
    commit = sys.argv[1]
    result = select(commit, json.loads(fetch(commit, "index.json")))
    Path("essentials.json").write_bytes((json.dumps(result, sort_keys=True, indent=2) + "\n").encode())
