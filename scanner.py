"""Run narrowly scoped Nmap discovery and service detection."""
import shutil
import subprocess
from .scope import validate_ip_or_network, ScopeError

def run_nmap(target, ports=None, authorized=False):
    if not authorized:
        raise ScopeError("Confirm authorization by passing --authorized.")
    parsed = validate_ip_or_network(target)
    if not shutil.which("nmap"):
        raise RuntimeError("Nmap is not installed. Install it with: sudo apt install nmap")

    command = ["nmap", "-n", "-T3"]
    if ports:
        # Accept only comma-separated TCP port numbers.
        values = ports.split(",")
        if not all(p.isdigit() and 1 <= int(p) <= 65535 for p in values):
            raise ValueError("Ports must be comma-separated numbers from 1 to 65535.")
        command += ["-sV", "--version-light", "-p", ",".join(values)]
    else:
        command += ["-sn"]

    command.append(str(parsed))
    result = subprocess.run(command, capture_output=True, text=True, timeout=300, check=False)
    return {
        "target": str(parsed),
        "command": " ".join(command),
        "return_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
    }
