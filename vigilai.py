import json
import requests
from rich import print

def load_config():
    try:
        with open("config.json", "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"[bold red]Config Load Error:[/bold red] {e}")
        return {"threat_feed": ""}

def run_vigilai():
    config = load_config()
    endpoint = config.get("threat_feed", "")
    if not endpoint:
        print("[bold red]No threat feed configured.[/bold red]")
        return

    print(f"[bold cyan]VigilAI:[/bold cyan] Fetching threat data from {endpoint}...")
    try:
        response = requests.get(endpoint, timeout=10)
        response.raise_for_status()
        threats = response.json()
        print(f"[bold green]Threats Detected:[/bold green] {len(threats)}")
        for threat in threats:
            print(f"- {threat['id']}: {threat['description']}")
    except Exception as e:
        print(f"[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    run_vigilai()
