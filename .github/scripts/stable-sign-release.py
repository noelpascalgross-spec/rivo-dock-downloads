#!/usr/bin/env python3
"""Sign only an explicitly approved immutable installer in the exact public feed."""
import argparse
import base64
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

REPO = "noelpascalgross-spec/rivo-dock-downloads"
REPO_ID = 1514339390
VER = re.compile(r"(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}\Z")
SHA = re.compile(r"[0-9a-f]{64}\Z")
MAX_INSTALLER = 100 * 1024 * 1024
MAX_META = 96 * 1024


def version(v):
    if not isinstance(v, str) or not VER.fullmatch(v):
        raise ValueError("Invalid version")
    return tuple(map(int, v.split(".")))


def run(args, capture=False, **kwargs):
    r = subprocess.run(args, stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
                       stderr=subprocess.PIPE, check=False, **kwargs)
    if r.returncode != 0:
        raise RuntimeError(f"{args[0]} failed (exit {r.returncode})")
    return r.stdout


def repo_identity(info):
    if (info.get("id") != REPO_ID or info.get("full_name") != REPO
            or info.get("private") is not False or info.get("default_branch") != "main"):
        raise ValueError("Refusing wrong or non-public repository")


def verify_metadata(ref, pub, directory):
    if ref.is_symlink() or ref.stat().st_size > MAX_META:
        raise ValueError("Invalid manifest path or size")
    env = json.loads(ref.read_bytes())
    if set(env) != {"manifest", "signature"}:
        raise ValueError("Invalid envelope")
    payload = base64.b64decode(env["manifest"], validate=True)
    sig = base64.b64decode(env["signature"], validate=True)
    m, s = directory / "verify.json", directory / "verify.minisig"
    m.write_bytes(payload)
    s.write_bytes(sig)
    run(["minisign", "-V", "-p", str(pub), "-m", str(m), "-x", str(s)], stdin=subprocess.DEVNULL)
    data = json.loads(payload)
    version(data["version"])
    if (set(data) != {"version","file","size","sha256","notes","pub_date","product","platform","channel"}
            or data["product"] != "rivo-dock" or data["channel"] != "stable"
            or data["platform"] != "windows-x86_64" or data["file"] != f'RIVO_Dock_{data["version"]}_x64-setup.exe'
            or type(data["size"]) is not int or not 2 <= data["size"] <= MAX_INSTALLER
            or not SHA.fullmatch(data["sha256"]) or len(data["notes"].encode()) > 16384
            or len(data["pub_date"]) > 80):
        raise ValueError("Invalid release metadata")
    return data


def prepare(root, v, digest, notes, secret, pub):
    if version(v) < (1, 0, 5) or not SHA.fullmatch(digest) or len(notes.encode()) > 16384:
        raise ValueError("Invalid release inputs")
    name = f"RIVO_Dock_{v}_x64-setup.exe"
    src = root / name
    if src.is_symlink() or not src.is_file() or not 2 <= src.stat().st_size <= MAX_INSTALLER:
        raise ValueError("Installer absent or too large")
    with src.open("rb") as f:
        if f.read(2) != b"MZ":
            raise ValueError("Invalid Windows executable")
        f.seek(0)
        actual = hashlib.file_digest(f, "sha256").hexdigest()
    if actual != digest:
        raise ValueError("Approved hash does not match staged installer")
    if pub.is_symlink() or not pub.is_file():
        raise ValueError("Pinned public key missing")
    latest = root / "latest.json"
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        if latest.exists() or latest.is_symlink():
            old = verify_metadata(latest, pub, tmp)
            if version(v) < version(old["version"]):
                raise ValueError("No downgrade")
            if version(v) == version(old["version"]):
                if old["sha256"] != digest or old["size"] != src.stat().st_size:
                    raise ValueError("Published version is immutable")
                print("Verified idempotent release: " + v)
                return
        key = tmp / "automation.sec"
        fd = os.open(key, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(secret.rstrip() + "\n")
        meta = dict(version=v,file=name,size=src.stat().st_size,sha256=digest,notes=notes,
            pub_date=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            product="rivo-dock",platform="windows-x86_64",channel="stable")
        m, s = tmp / "manifest.json", tmp / "manifest.minisig"
        m.write_bytes(json.dumps(meta,ensure_ascii=False,separators=(",",":")).encode())
        run(["minisign","-S","-s",str(key),"-m",str(m),"-x",str(s)],stdin=subprocess.DEVNULL,timeout=60)
        env = dict(manifest=base64.b64encode(m.read_bytes()).decode(), signature=base64.b64encode(s.read_bytes()).decode())
        candidate = tmp / "latest.json"
        candidate.write_text(json.dumps(env,separators=(",",":")),encoding="utf-8")
        assert verify_metadata(candidate,pub,tmp) == meta
        fd, pending = tempfile.mkstemp(prefix=".rivo-release-",dir=root)
        try:
            with os.fdopen(fd,"wb") as f:
                f.write(candidate.read_bytes())
                f.flush()
                os.fsync(f.fileno())
            os.replace(pending,latest)
        finally:
            if os.path.exists(pending):
                os.unlink(pending)
    print("Verified signed stable manifest for " + v)


def main():
    if os.environ.get("GITHUB_REPOSITORY") != REPO or os.environ.get("GITHUB_REPOSITORY_ID") != str(REPO_ID) or os.environ.get("GITHUB_REF") != "refs/heads/main" or os.environ.get("GITHUB_EVENT_NAME") != "workflow_dispatch":
        raise ValueError("Workflow may run only from the approved public main branch")
    repo_identity(json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_bytes())["repository"])
    repo_identity(json.loads(run(["gh","api","repos/"+REPO],capture=True)))
    secret = os.environ.pop("RIVO_SIGNING_KEY", "")
    if not secret:
        raise ValueError("Dedicated signing secret is missing")
    prepare(Path.cwd(),os.environ["RIVO_VERSION"],os.environ["RIVO_SHA256"],os.environ.get("RIVO_NOTES",""),secret,Path("signing/stable.pub").resolve())


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        # Never output secret-bearing child output, constructor args, or raw input.
        print("Stable release refused: "+(str(exc) if isinstance(exc,(ValueError,RuntimeError)) else type(exc).__name__))
        raise SystemExit(1) from None
