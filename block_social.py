#!/usr/bin/env python3
"""
Block social media sites by redirecting them in the hosts file.
"""

import sys
import platform
import os

# Sites to be blocked, add or remove whatever you want
SITES = [
    "twitter.com", "www.twitter.com", "x.com", "www.x.com",
    "facebook.com", "www.facebook.com", "m.facebook.com",
    "instagram.com", "www.instagram.com",
    "tiktok.com", "www.tiktok.com",
]

REDIRECT = "127.0.0.1"
MARKER_START = "# BLOCKED_BY_SCRIPT_START"
MARKER_END = "# BLOCKED_BY_SCRIPT_END"

def get_hosts_path():
    system = platform.system()
    if system == "Windows":
        return r"C:\Windows\System32\drivers\etc\hosts"
    else:  # Linux / Mac
        return "/etc/hosts"

def is_blocked(content):
    return MARKER_START in content

def block(hosts_path):
    with open(hosts_path, "r") as f:
        content = f.read()

    if is_blocked(content):
        print("Already blocked. No way to escape.")
        return

    lines = [MARKER_START]
    for site in SITES:
        lines.append(f"{REDIRECT}\t{site}")
    lines.append(MARKER_END)

    with open(hosts_path, "a") as f:
        f.write("\n" + "\n".join(lines) + "\n")

    print("Blocked:")
    for site in SITES:
        print(f"  - {site}")

def unblock(hosts_path):
    with open(hosts_path, "r") as f:
        content = f.read()

    if not is_blocked(content):
        print("Nothing is blocked.")
        return

    lines = content.splitlines()
    new_lines = []
    skip = False
    for line in lines:
        if line.strip() == MARKER_START:
            skip = True
            continue
        if line.strip() == MARKER_END:
            skip = False
            continue
        if not skip:
            new_lines.append(line)

    with open(hosts_path, "w") as f:
        f.write("\n".join(new_lines) + "\n")

    print("Unblocked.")

def main():
    hosts_path = get_hosts_path()

    if not os.path.exists(hosts_path):
        print(f"Hosts file not found: {hosts_path}")
        sys.exit(1)

    if len(sys.argv) < 2 or sys.argv[1] not in ("block", "unblock"):
        print("Usage:")
        print("  python block_social.py block    -> Block the sites")
        print("  python block_social.py unblock  -> Unblock the sites")
        sys.exit(1)

    try:
        if sys.argv[1] == "block":
            block(hosts_path)
        else:
            unblock(hosts_path)
    except PermissionError:
        print("Permission denied. Run as Administrator (Windows) or with sudo (Linux/macOS).")
        sys.exit(1)

if __name__ == "__main__":
    main()
