# block-social

A small Python script that blocks social media sites by redirecting them to `127.0.0.1` in your system's hosts file. No dependencies, works on Windows, Linux, and macOS.

## Blocked sites

- Twitter / X
- Facebook
- Instagram
- TikTok

Edit the `SITES` list in `block_social.py` to add or remove sites.

## Usage

The hosts file needs admin rights to modify.

**Windows** (run the terminal as Administrator):

```
python block_social.py block
python block_social.py unblock
```

**Linux / macOS:**

```
sudo python3 block_social.py block
sudo python3 block_social.py unblock
```

## How it works

`block` appends a section like this to the hosts file:

```
# BLOCKED_BY_SCRIPT_START
127.0.0.1	twitter.com
127.0.0.1	www.twitter.com
...
# BLOCKED_BY_SCRIPT_END
```

`unblock` removes everything between the two markers and leaves the rest of the file untouched. Running `block` twice does nothing the second time.

## Notes

- If a site still loads after blocking, flush the DNS cache and restart the browser:
  - Windows: `ipconfig /flushdns`
  - macOS: `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder`
  - Linux (systemd-resolved): `resolvectl flush-caches`
- Browsers using DNS over HTTPS (Secure DNS) may bypass the hosts file. Turn it off in browser settings if the block doesn't work.
- Hosts file location:
  - Windows: `C:\Windows\System32\drivers\etc\hosts`
  - Linux / macOS: `/etc/hosts`
