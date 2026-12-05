
import httpx
from concurrent.futures import ThreadPoolExecutor

def check(domain):
    domain = domain.strip()

    if not domain:
        return

    if not domain.startswith(("http://", "https://")):
        domain = "https://" + domain

    try:
        response = httpx.get(
            domain,
            timeout=10,
            follow_redirects=True
        )

        print(f"[{response.status_code}] {domain}")

    except httpx.RequestError as e:
        print(f"[ERROR] {domain}: {e}")

with open("subdomains.txt", "r") as f:
    domains = f.readlines()

with ThreadPoolExecutor(max_workers=10) as executor:
    executor.map(check, domains)
