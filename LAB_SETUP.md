# Controlled Lab Setup

## Recommended topology

Use VirtualBox **Host-only Adapter** or an isolated internal network. Do not bridge intentionally vulnerable machines to a public or home network.

Example:
- Kali Linux: `192.168.56.10`
- A second Linux VM you control: `192.168.56.11`
- Host-only subnet: `192.168.56.0/24`

These are example addresses only. Check the actual addresses assigned by your own VirtualBox host-only network before scanning.

## Steps

1. In VirtualBox, open Tools → Network → Host-only Networks.
2. Create or select a host-only network.
3. Attach both lab VMs to that same host-only network.
4. Boot both VMs and check addresses using `ip -br addr`.
5. Confirm that the target VM is yours and reachable.
6. Run discovery from Kali:

```bash
python3 -m reconlab.cli scan --target YOUR_PRIVATE_LAB_SUBNET/24 --authorized
```

7. Select one host you control and scan only a few known TCP ports:

```bash
python3 -m reconlab.cli scan --target YOUR_TARGET_PRIVATE_IP --ports 22,80,443,8000 --authorized
```

8. Review `reports/latest.html` and `reports/latest.json`.

## Evidence checklist

- [ ] VirtualBox host-only network configuration
- [ ] `ip -br addr` output from the lab VMs
- [ ] Host discovery output
- [ ] Limited service scan output
- [ ] Generated HTML report
- [ ] Short explanation of each verified finding

Never include credentials, tokens, personal data, or unredacted sensitive host details in public evidence.
