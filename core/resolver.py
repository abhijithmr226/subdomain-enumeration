import dns.asyncresolver
import asyncio

resolver = dns.asyncresolver.Resolver()
resolver.timeout = 3
resolver.lifetime = 3

async def resolve(domain):
    try:
        answers = await resolver.resolve(domain, "A")
        return domain, [r.address for r in answers]
    except:
        return None
