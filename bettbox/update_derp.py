"""Refresh the Bettbox direct IP list using the public Tailscale DERP map."""
from ipaddress import ip_address
import json
from pathlib import Path
from urllib.request import urlopen

URL = "https://controlplane.tailscale.com/derpmap/default"
NETWORKS = ("192.168.31.0/24", "100.64.0.0/10", "fd7a:115c:a1e0::/48")


def main():
    with urlopen(URL, timeout=20) as response:
        regions = json.load(response)["Regions"]
    addresses = set()
    for region in regions.values():
        for node in region["Nodes"]:
            for key, version in (("IPv4", 4), ("IPv6", 6)):
                value = node.get(key)
                if not value or value == "none":
                    continue
                ip = ip_address(value)
                if ip.version != version or not ip.is_global or ip.is_multicast:
                    raise ValueError(f"Unexpected DERP address: {value}")
                addresses.add(ip)
    if not addresses:
        raise ValueError("Empty DERP map")
    rows = ["payload:", *(f"  - '{net}'" for net in NETWORKS), f"  # {URL}"]
    for ip in sorted(addresses, key=lambda addr: (addr.version, int(addr))):
        rows.append(f"  - '{ip}/{ip.max_prefixlen}'")
    Path(__file__).with_name("direct-ip.yaml").write_bytes(("\n".join(rows) + "\n").encode())
    print(f"{len(NETWORKS)} private ranges, {len(addresses)} DERP addresses")


if __name__ == "__main__":
    main()
