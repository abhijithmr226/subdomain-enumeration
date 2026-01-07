from rich.console import Console
from rich.table import Table
import json

console = Console()

def print_results(subdomains):
    table = Table(title="Discovered Subdomains")
    table.add_column("Subdomain", style="cyan")

    for sub in sorted(subdomains):
        table.add_row(sub)

    console.print(table)

def save_txt(subdomains, filename):
    with open(filename, "w") as f:
        for s in sorted(subdomains):
            f.write(s + "\n")

def save_json(subdomains, filename):
    with open(filename, "w") as f:
        json.dump(sorted(subdomains), f, indent=2)
