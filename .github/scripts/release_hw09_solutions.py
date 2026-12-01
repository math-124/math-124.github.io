"""Publish the prepared Fall 2026 HW 9 solutions after their release time."""

import hashlib
import io
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import tempfile
import time
from datetime import datetime, timedelta, timezone
from urllib.request import Request, urlopen

START = datetime(2026, 12, 1, 5, 10, tzinfo=timezone.utc)
END = datetime(2026, 12, 2, 5, tzinfo=timezone.utc)
SITE = "https://math124.org"
RESOURCE = Path("resources/homeworks/hw09")
PACKAGE = Path("_incoming/hw09-solutions-2026.tar.gz.enc")
MODULE = Path("_modules/week-13.md")
MARKER = Path(".github/releases/hw09-solutions-2026.complete")
STUDENT_PDF_SHA = "f236d2bdbe28495b3397ebadd654c5ab1c9d63e7e312c72a6039e9b39bb382f9"
STUDENT_PAGE_SHA = "ba419a90ca907b760a212c5d75039c0cc9cb9ee0014835cf7a38fd2977dc87cb"
PACKAGE_SHA = "bafbe314b0e06fb14ab502a38af0950c204fd276448232be5aef2cfffcb78d60"
SOLUTION_PDF_SHA = "a574576d754eec3effe64165d7af663604da01bccd3f64dcacf60784a2c1760c"
PAYLOAD_FILES = {"index.md", "hw09-solutions.pdf"}
HOMEWORK_LINK = "../resources/homeworks/hw09/"


def wait_for_release():
    now = datetime.now(timezone.utc)
    if not START - timedelta(hours=6) <= now < END:
        return False
    while (remaining := (START - datetime.now(timezone.utc)).total_seconds()) > 0:
        time.sleep(min(remaining, 30))
    return datetime.now(timezone.utc) < END


def prepare_release(validate_only):
    module = MODULE.read_text()
    events = list(re.finditer(r"(?m)^      - name: HW 9\n(?:^        .+\n)*", module))
    if len(events) != 1:
        raise RuntimeError("Expected exactly one HW 9 homepage event.")
    event = events[0]
    if (
        "        type: hw\n" not in event[0]
        or f"        problems: {HOMEWORK_LINK}\n" not in event[0]
    ):
        raise RuntimeError("The HW 9 homepage link changed.")

    if MARKER.exists():
        if hashlib.sha256((RESOURCE / "hw09-solutions.pdf").read_bytes()).hexdigest() != SOLUTION_PDF_SHA:
            raise RuntimeError("The released solutions PDF changed.")
        print("HW 9 solutions are already committed.")
        return False

    published = {"hw09.pdf": STUDENT_PDF_SHA, "index.md": STUDENT_PAGE_SHA}
    for name, expected in published.items():
        if hashlib.sha256((RESOURCE / name).read_bytes()).hexdigest() != expected:
            raise RuntimeError(f"The posted HW 9 {name} changed. Review the package before releasing.")

    payload = subprocess.run(
        [
            "openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "200000",
            "-pass", "env:HW09_RELEASE_PASSWORD", "-in", str(PACKAGE),
        ],
        check=True, capture_output=True,
    ).stdout
    if hashlib.sha256(payload).hexdigest() != PACKAGE_SHA:
        raise RuntimeError("The decrypted package did not match the reviewed release.")

    sys.path.insert(0, str(Path("scripts").resolve()))
    from check_assignment_html import check_source_markdown

    with tempfile.TemporaryDirectory() as directory:
        staging = Path(directory) / "hw09"
        with tarfile.open(fileobj=io.BytesIO(payload), mode="r:gz") as archive:
            members = archive.getmembers()
            if len(members) != len(PAYLOAD_FILES) or {m.name for m in members} != PAYLOAD_FILES:
                raise RuntimeError("Unexpected files in the HW 9 release package.")
            for member in members:
                if not member.isfile():
                    raise RuntimeError("Expected a regular file in the HW 9 release package.")
                destination = staging / member.name
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(archive.extractfile(member).read())
        (staging / "imgs").symlink_to((RESOURCE / "imgs").resolve(), target_is_directory=True)
        page = staging / "index.md"
        failures = check_source_markdown(page, allow_solutions=True)
        if failures:
            raise RuntimeError("\n".join(failures))
        if "<summary>Solution</summary>" not in page.read_text() or "hw09-solutions.pdf" not in page.read_text():
            raise RuntimeError("The HW 9 page must include the solutions and their PDF link.")
        if validate_only:
            print("The encrypted HW 9 package matches the posted assignment and passes validation.")
            return False
        for name in sorted(PAYLOAD_FILES):
            destination = RESOURCE / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes((staging / name).read_bytes())

    updated_event = re.sub(r"(?m)^        solutions:.*\n", "", event[0])
    updated_event += "        solutions: true\n"
    MODULE.write_text(module[:event.start()] + updated_event + module[event.end():])
    MARKER.parent.mkdir(parents=True, exist_ok=True)
    MARKER.write_text("Released Fall 2026 HW 9 solutions.\n")
    return True


def fetch(path):
    request = Request(f"{SITE}/{path}?hw09-release={time.time_ns()}", headers={"Cache-Control": "no-cache"})
    with urlopen(request, timeout=20) as response:
        return response.read()


def live():
    try:
        homepage = fetch("").decode()
        page = fetch(f"{RESOURCE}/").decode()
        pdf = fetch(f"{RESOURCE}/hw09-solutions.pdf")
    except OSError:
        return False
    homepage_link = r'<a\b[^>]*href=["\'][^"\']*resources/homeworks/hw09/["\'][^>]*>\s*<b>'
    pdf_link = r'href=["\'][^"\']*hw09-solutions\.pdf["\']'
    return (
        re.search(homepage_link, homepage) is not None
        and re.search(pdf_link, page) is not None
        and re.search(r"<summary>\s*Solution\s*</summary>", page) is not None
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
                raise SystemExit("The homepage, HW 9 solutions page, and solutions PDF did not all go live.")
            time.sleep(30)
        print(f"Verified the live homepage link and solutions at {SITE}/{RESOURCE}/")
    else:
        raise SystemExit(f"Unknown command {command}")
