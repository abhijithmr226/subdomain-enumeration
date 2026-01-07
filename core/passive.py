import requests
import aiohttp
import asyncio

CRT_URL = "https://crt.sh/?q=%25.{}&output=json"

async def fetch_crtsh(domain: str) -> set:
    subdomains = set()
    try:
        r = requests.get(CRT_URL.format(domain), timeout=10)
        for entry in r.json():
            name = entry.get("name_value", "")
            for sub in name.split("\n"):
                if sub.endswith(domain):
                    subdomains.add(sub.strip())
    except Exception:
        pass
    return subdomains

async def fetch_wayback(domain: str) -> set:
    url = f"http://web.archive.org/cdx/search/cdx?url=*.{domain}&output=json&fl=original"
    subdomains = set()
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as resp:
                if resp.status == 200:
                    try:
                        data = await resp.json()
                        if isinstance(data, list) and len(data) > 1:
                            for row in data[1:]:
                                if isinstance(row, list) and len(row) > 0:
                                    host = row[0].split("/")[2]
                                    if host.endswith(domain):
                                        subdomains.add(host)
                    except (ValueError, KeyError, IndexError):
                        pass
    except Exception:
        pass
    return subdomains

async def passive_enum(domain: str) -> set:
    results = await asyncio.gather(
        fetch_crtsh(domain),
        fetch_wayback(domain)
    )
    return set.union(*results)
