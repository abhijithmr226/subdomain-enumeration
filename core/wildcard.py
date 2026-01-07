import dns.resolver
import random
import string

def random_sub(domain):
    rand = ''.join(random.choice(string.ascii_lowercase) for _ in range(10))
    return f"{rand}.{domain}"

def has_wildcard(domain):
    try:
        test = random_sub(domain)
        dns.resolver.resolve(test, "A")
        return True
    except:
        return False
