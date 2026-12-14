"""Collect basic local Linux host information."""
import getpass
import platform
import socket
import subprocess

def _command_output(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=5, check=False)
        return result.stdout.strip() or result.stderr.strip() or "Unavailable"
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return "Unavailable"

def collect_inventory():
    return {
        "hostname": socket.gethostname(),
        "username": getpass.getuser(),
        "os": platform.platform(),
        "kernel": platform.release(),
        "architecture": platform.machine(),
        "ip_addresses": _command_output(["hostname", "-I"]),
        "listening_sockets": _command_output(["ss", "-lntup"]),
    }
