class PortfolioService:
    def __init__(
        self,
        price_repo,
        portfolio_repo,
        portfolio_items_repo,
        materials_repo,
        coin_repo,
        fetcher
    ):
        self.price_repo = price_repo
        self.portfolio_repo = portfolio_repo
        self.portfolio_items_repo = portfolio_items_repo
        self.materials_repo = materials_repo
        self.coin_repo = coin_repo
        self.fetcher = fetcher

    def update_prices_only(self):
        holdings = self.portfolio_items_repo.get_all()
        total_value = 0
        weights = {"GOLD": 0.0, "SILVER": 0.0, "BRONZE": 0.0, "PLATINUM": 0.0}

        for h in holdings:
            code = h["item_code"]
            qty = h["quantity"]

            price = self.fetcher.fetch_price(code)
            self.price_repo.insert_price_if_changed(code, price)
            total_value += price * qty

            mats = self.materials_repo.get_all_by_item(code)
            for m in mats:
                if m["metal"] in weights:
                    weights[m["metal"]] += m["weight_grams"] * qty

        self._snapshot(total_value, weights)

    def full_update_all_items(self):
        holdings = self.portfolio_items_repo.get_all()
        total_value = 0
        weights = {"GOLD": 0.0, "SILVER": 0.0, "BRONZE": 0.0, "PLATINUM": 0.0}

        for h in holdings:
            code = h["item_code"]
            qty = h["quantity"]

            data = self.fetcher.fetch_full_item_data(code)

            self.coin_repo.upsert_coin(code, data["name"])
            self.price_repo.insert_price_if_changed(code, data["price"])
            self.materials_repo.replace_materials(code, data["materials"])

            total_value += data["price"] * qty
            for m in data["materials"]:
                if m["metal"] in weights:
                    weights[m["metal"]] += m["weight_grams"] * qty

        self._snapshot(total_value, weights)

    def _snapshot(self, total_value, weights):
        last = self.portfolio_repo.get_last_snapshot()
        pct = None
        if last and last > 0:
            pct = round(((total_value - last) / last) * 100, 2)

        self.portfolio_repo.insert_snapshot(
            weights["GOLD"],
            weights["SILVER"],
            total_value,
            pct
        )
