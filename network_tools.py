import platform
import re
import subprocess


def check_host(hostname: str) -> str:
    """Safely ping a validated hostname."""

    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9.-]{0,252}", hostname):
        return "Invalid hostname"

    flag = "-n" if platform.system() == "Windows" else "-c"

    result = subprocess.run(
        ["ping", flag, "1", hostname],
        shell=False,
        check=False,
        capture_output=True,
        text=True,
        timeout=5,
    )

    return result.stdout or result.stderr
