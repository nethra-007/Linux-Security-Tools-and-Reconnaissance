"""Strict target validation for the ReconLab training project."""
import ipaddress
import re

class ScopeError(ValueError):
    """Raised when a target is outside the permitted lab scope."""

def validate_ip_or_network(target: str):
    try:
        obj = ipaddress.ip_network(target, strict=False) if "/" in target else ipaddress.ip_address(target)
    except ValueError as exc:
        raise ScopeError("Target must be a valid IPv4 address or network.") from exc

    if obj.version != 4:
        raise ScopeError("Only IPv4 targets are supported in this training build.")

    if isinstance(obj, ipaddress.IPv4Network):
        if not obj.is_private or obj.prefixlen < 24:
            raise ScopeError("Only private IPv4 networks of /24 or smaller are permitted.")
    else:
        if not (obj.is_private or obj.is_loopback or obj.is_link_local):
            raise ScopeError("Public IP addresses are outside this lab's permitted scope.")

    return obj

def validate_authorized_domain(domain: str, allowlist_path="config/authorized_domains.txt"):
    domain = domain.strip().lower().rstrip(".")
    if not re.fullmatch(r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)(?:\.(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?))*", domain):
        raise ScopeError("Enter a valid DNS domain name.")
    try:
        with open(allowlist_path, encoding="utf-8") as handle:
            allowed = {
                line.strip().lower().rstrip(".")
                for line in handle
                if line.strip() and not line.lstrip().startswith("#")
            }
    except FileNotFoundError as exc:
        raise ScopeError("Domain allowlist not found.") from exc

    if domain not in allowed:
        raise ScopeError("Domain is not in config/authorized_domains.txt. Add only a domain you own or are authorized to test.")
    return domain
