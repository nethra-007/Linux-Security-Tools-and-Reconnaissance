"""Basic DNS resolution for explicitly allowlisted domains."""
import socket
from .scope import validate_authorized_domain

def resolve_domain(domain, allowlist_path="config/authorized_domains.txt"):
    checked = validate_authorized_domain(domain, allowlist_path)
    try:
        records = sorted({item[4][0] for item in socket.getaddrinfo(checked, None, type=socket.SOCK_STREAM)})
    except socket.gaierror as exc:
        records = []
        error = str(exc)
    else:
        error = None
    return {"domain": checked, "resolved_addresses": records, "error": error}
