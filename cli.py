"""Command-line interface for ReconLab."""
import argparse
import json
from .inventory import collect_inventory
from .scanner import run_nmap
from .dns_tools import resolve_domain
from .report import write_report

def main():
    parser = argparse.ArgumentParser(description="ReconLab: controlled reconnaissance for authorized lab targets.")
    sub = parser.add_subparsers(dest="action", required=True)

    sub.add_parser("inventory", help="Collect basic local Linux host information.")

    scan = sub.add_parser("scan", help="Discover hosts or enumerate selected TCP services on a private lab target.")
    scan.add_argument("--target", required=True)
    scan.add_argument("--ports", help="Optional comma-separated TCP ports, e.g. 22,80,443,8000")
    scan.add_argument("--authorized", action="store_true", help="Confirm you own the target or have written permission.")

    dns = sub.add_parser("dns", help="Resolve an explicitly allowlisted authorized domain.")
    dns.add_argument("--domain", required=True)
    dns.add_argument("--authorized", action="store_true", help="Confirm you own the domain or have written permission.")

    args = parser.parse_args()

    if args.action == "inventory":
        data = collect_inventory()
        print(json.dumps(data, indent=2))
        write_report("Local Linux Inventory", data)
    elif args.action == "scan":
        data = run_nmap(args.target, args.ports, args.authorized)
        print(data["stdout"])
        if data["stderr"]:
            print(data["stderr"])
        write_report("Private Lab Network Scan", data)
    elif args.action == "dns":
        if not args.authorized:
            parser.error("DNS lookup requires --authorized.")
        data = resolve_domain(args.domain)
        print(json.dumps(data, indent=2))
        write_report("Authorized Domain DNS Resolution", data)

    print("\nReports saved in reports/latest.json and reports/latest.html")

if __name__ == "__main__":
    main()
