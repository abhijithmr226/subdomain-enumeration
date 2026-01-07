import asyncio
from core.resolver import resolve

async def brute_force(domain: str, wordlist: list) -> set:
    """Brute force subdomains using wordlist"""
    subdomains = set()
    tasks = []
    
    for word in wordlist:
        subdomain = f"{word}.{domain}"
        tasks.append(resolve(subdomain))
    
    results = await asyncio.gather(*tasks)
    
    for result in results:
        if result is not None:
            subdomain, ips = result
            subdomains.add(subdomain)
            print(f"[+] {subdomain} -> {', '.join(ips)}")
    
    return subdomains
