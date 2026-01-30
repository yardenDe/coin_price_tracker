import requests
import time
import random
import re
from bs4 import BeautifulSoup


class PriceFetcher:
    BASE_URL = "https://il.israelmint.com/he"

    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept-Language": "he-IL,he;q=0.9,en-US;q=0.8,en;q=0.7",
    }

    def _sleep(self):
        time.sleep(random.uniform(0.8, 1.5))

    def fetch_price(self, item_code: str) -> int:
        self._sleep()
        url = f"{self.BASE_URL}/{item_code}.html"
        r = requests.get(url, headers=self.HEADERS, timeout=20)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        node = soup.find("meta", {"property": "product:price:amount"})
        if not node:
            raise ValueError(item_code)
        return int(float(node["content"]))

    def fetch_full_item_data(self, item_code: str) -> dict:
        self._sleep()
        url = f"{self.BASE_URL}/{item_code}.html"
        r = requests.get(url, headers=self.HEADERS, timeout=20)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")

        title_el = soup.select_one("h1.page-title")
        name = title_el.get_text(strip=True) if title_el else item_code

        price = self.fetch_price(item_code)

        specs = {}
        rows = soup.select("#product-attribute-specs-table tr")
        for row in rows:
            th = row.select_one("th")
            td = row.select_one("td")
            if th and td:
                specs[th.get_text(strip=True)] = td.get_text(strip=True)

        materials = []

        if "מתכת" in specs and "משקל" in specs:
            metal_map = {
                "זהב": "GOLD",
                "כסף": "SILVER",
                "ארד": "BRONZE",
                "פלטינה": "PLATINUM",
            }

            metals_raw = [m.strip() for m in specs["מתכת"].split("+")]
            metals = [metal_map[m] for m in metals_raw if m in metal_map]

            def parse_weight(part: str):
                part = part.strip()

                if "אונק" in part:
                    match = re.search(r"([\d.]+)", part)
                    if not match:
                        return None
                    qty = float(match.group(1))
                    return qty * 31.1035

                if "גרם" in part:
                    match = re.search(r"([\d.]+)", part)
                    if not match:
                        return None
                    return float(match.group(1))

                return None

            weights_raw = [w.strip() for w in specs["משקל"].split(",")]
            weights = [parse_weight(w) for w in weights_raw]

            for metal, weight in zip(metals, weights):
                if weight is not None:
                    materials.append({
                        "metal": metal,
                        "weight_grams": weight
                    })

        return {
            "name": name,
            "price": price,
            "materials": materials
        }
