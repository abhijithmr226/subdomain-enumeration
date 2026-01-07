import argparse
import asyncio
from utils.validators import validate_domain
from core.passive import passive_enum
from core.active import brute_force
from core.wildcard import has_wildcard
from utils.output import print_results, save_txt

def load_wordlist(path):
    with open(path) as f:
        return [x.strip() for x in f]

async def run(domain, wordlist):
    print("[*] Passive enumeration...")
    subs = await passive_enum(domain)

    print("[*] Checking wildcard DNS...")
    if not has_wildcard(domain):
        print("[*] Active enumeration...")
        words = load_wordlist(wordlist)
        active = await brute_force(domain, words)
        subs.update(active)

    print_results(subs)
    save_txt(subs, f"{domain}_subs.txt")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Professional Subdomain Enumerator")
    parser.add_argument("domain", help="Target domain")
    parser.add_argument("-w", "--wordlist", default="wordlists/common.txt")

    args = parser.parse_args()

    if not validate_domain(args.domain):
        print("Invalid domain")
        exit(1)

    asyncio.run(run(args.domain, args.wordlist))
