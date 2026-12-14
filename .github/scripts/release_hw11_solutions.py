"""Publish the prepared Fall 2026 HW 11 solutions after their release time."""

import hashlib
import io
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile
import tempfile
import time
from datetime import datetime, timedelta, timezone
from urllib.request import Request, urlopen

START = datetime(2026, 12, 15, 5, 23, tzinfo=timezone.utc)
END = START + timedelta(days=2)
SITE = "https://math124.org"
RESOURCE = Path("resources/homeworks/hw11")
PACKAGE = Path("_incoming/hw11-solutions-2026.zip.enc")
MODULE = Path("_modules/week-15.md")
MARKER = Path(".github/releases/hw11-solutions-2026.complete")
STUDENT_PDF_SHA = "1126c13929306f020c100dd7f326dcc0feaa326d19de6f8e247a627e202fa3e9"
STUDENT_PAGE_SHA = "2d3042c634a45817fa98c7983911ac7273d86ec2f732bc782a0fe0372f8f5005"
PACKAGE_SHA = "d9fbd4c16d730d47d7e1464e5cda4170c7876916001d2a07e7c3c65d3ffcd551"
SOLUTION_PDF_SHA = "0caef540405d9aa3e332b958068d283b621417dc2b364e03888b30c2c4a004b0"
PAYLOAD_FILES = {
    "hw11-solutions.pdf",
    "imgs/hw11-plot-01.png",
    "index.md",
}
HOMEWORK_LINK = "../resources/homeworks/hw11/"


def wait_for_release():
    now = datetime.now(timezone.utc)
    if not START - timedelta(hours=2) <= now < END:
        return False
    while (remaining := (START - datetime.now(timezone.utc)).total_seconds()) > 0:
        time.sleep(min(remaining, 30))
    return datetime.now(timezone.utc) < END


def prepare_release(validate_only):
    module = MODULE.read_text()
    events = list(re.finditer(r"(?m)^      - name: HW 11\n(?:^        .+\n)*", module))
    if len(events) != 1:
        raise RuntimeError("Expected exactly one HW 11 homepage event.")
    event = events[0]
    if (
        "        type: hw\n" not in event[0]
        or f"        problems: {HOMEWORK_LINK}\n" not in event[0]
    ):
        raise RuntimeError("The HW 11 homepage link changed.")

    if MARKER.exists():
        if hashlib.sha256((RESOURCE / "hw11-solutions.pdf").read_bytes()).hexdigest() != SOLUTION_PDF_SHA:
            raise RuntimeError("The released solutions PDF changed.")
        print("HW 11 solutions are already committed.")
        return False

    published = {"hw11.pdf": STUDENT_PDF_SHA, "index.md": STUDENT_PAGE_SHA}
    for name, expected in published.items():
        if hashlib.sha256((RESOURCE / name).read_bytes()).hexdigest() != expected:
            raise RuntimeError(f"The posted HW 11 {name} changed. Review the package before releasing.")

    payload = subprocess.run(
        [
            "openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "200000",
            "-pass", "env:HW11_RELEASE_PASSWORD", "-in", str(PACKAGE),
        ],
        check=True, capture_output=True,
    ).stdout
    if hashlib.sha256(payload).hexdigest() != PACKAGE_SHA:
        raise RuntimeError("The decrypted package did not match the reviewed release.")

    sys.path.insert(0, str(Path("scripts").resolve()))
    from check_assignment_html import check_source_markdown

    with tempfile.TemporaryDirectory() as directory:
        staging = Path(directory) / "hw11"
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            members = archive.namelist()
            if len(members) != len(PAYLOAD_FILES) or set(members) != PAYLOAD_FILES:
                raise RuntimeError("Unexpected files in the HW 11 release package.")
            archive.extractall(staging)
        page = staging / "index.md"
        failures = check_source_markdown(page, allow_solutions=True)
        if failures:
            raise RuntimeError("\n".join(failures))
        if page.read_text().count("<summary>Solution</summary>") != 14 or "hw11-solutions.pdf" not in page.read_text():
            raise RuntimeError("The HW 11 page must include the solutions and their PDF link.")
        if validate_only:
            print("The encrypted HW 11 package matches the posted assignment and passes validation.")
            return False
        for name in sorted(PAYLOAD_FILES):
            destination = RESOURCE / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes((staging / name).read_bytes())

    updated_event = re.sub(r"(?m)^        solutions:.*\n", "", event[0])
    updated_event += "        solutions: true\n"
    MODULE.write_text(module[:event.start()] + updated_event + module[event.end():])
    MARKER.parent.mkdir(parents=True, exist_ok=True)
    MARKER.write_text("Released Fall 2026 HW 11 solutions.\n")
    return True


def fetch(path):
    request = Request(f"{SITE}/{path}?hw11-release={time.time_ns()}", headers={"Cache-Control": "no-cache"})
    with urlopen(request, timeout=20) as response:
        return response.read()


def live():
    try:
        homepage = fetch("").decode()
        page = fetch(f"{RESOURCE}/").decode()
        pdf = fetch(f"{RESOURCE}/hw11-solutions.pdf")
    except OSError:
        return False
    homepage_link = r'<a\b[^>]*href=["\'][^"\']*resources/homeworks/hw11/["\'][^>]*>\s*<b>'
    pdf_link = r'href=["\'][^"\']*hw11-solutions\.pdf["\']'
    return (
        re.search(homepage_link, homepage) is not None
        and re.search(pdf_link, page) is not None
        and len(re.findall(r"<summary>\s*Solution\s*</summary>", page)) == 14
        and hashlib.sha256(pdf).hexdigest() == SOLUTION_PDF_SHA
    )


def output(name, value):
    with open(os.environ["GITHUB_OUTPUT"], "a") as stream:
        stream.write(f"{name}={str(value).lower()}\n")


if __name__ == "__main__":
    command = sys.argv[1]
    if command == "window":
        output("due", wait_for_release())
    elif command == "prepare":
        validate_only = os.environ["VALIDATE_ONLY"] == "true"
        if not validate_only and not START <= datetime.now(timezone.utc) < END:
            raise SystemExit("Publication is outside the scheduled release window.")
        output("changed", prepare_release(validate_only))
    elif command == "live":
        output("live", live())
    elif command == "verify":
        deadline = time.monotonic() + 25 * 60
        while not live():
            if time.monotonic() >= deadline:
                raise SystemExit("The homepage, HW 11 solutions page, and solutions PDF did not all go live.")
            time.sleep(30)
        print(f"Verified the live homepage link and solutions at {SITE}/{RESOURCE}/")
    else:
        raise SystemExit(f"Unknown command {command}")
