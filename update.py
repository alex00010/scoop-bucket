"""Writes bucket/n1scan.json for the latest n1scan release.

Reads the release's checksums.txt, so the manifest always points at the
official binaries with their SHA-256. Run by .github/workflows/update.yml.
"""
import json
import os
import re
import urllib.request

REPO = "alex00010/n1scan"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "n1scan-bucket"})
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()


def main():
    tag = os.environ.get("N1SCAN_TAG") or json.loads(get(f"https://api.github.com/repos/{REPO}/releases/latest"))["tag_name"]
    version = tag.lstrip("v")
    sums = {}
    for line in get(f"https://github.com/{REPO}/releases/download/{tag}/checksums.txt").splitlines():
        parts = line.split()
        if len(parts) == 2:
            sums[parts[1]] = parts[0]
    base = f"https://github.com/{REPO}/releases/download"

    def arch(goarch):
        name = f"n1scan_{version}_windows_{goarch}.zip"
        if not re.fullmatch(r"[0-9a-f]{64}", sums.get(name, "")):
            raise SystemExit(f"no checksum for {name}")
        return {"url": f"{base}/{tag}/{name}", "hash": sums[name]}

    manifest = {
        "version": version,
        "description": "Find N+1 and slow queries by watching PostgreSQL traffic",
        "homepage": f"https://github.com/{REPO}",
        "license": "MIT",
        "architecture": {"64bit": arch("amd64"), "arm64": arch("arm64")},
        "bin": "n1scan.exe",
        "checkver": {"github": f"https://github.com/{REPO}"},
        "autoupdate": {
            "architecture": {
                "64bit": {"url": f"{base}/v$version/n1scan_$version_windows_amd64.zip"},
                "arm64": {"url": f"{base}/v$version/n1scan_$version_windows_arm64.zip"},
            },
            "hash": {"url": "$baseurl/checksums.txt"},
        },
    }
    with open("bucket/n1scan.json", "w", newline="\n") as f:
        json.dump(manifest, f, indent=4)
        f.write("\n")
    print(f"bucket/n1scan.json -> {tag}")


if __name__ == "__main__":
    main()
