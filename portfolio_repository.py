class PortfolioRepository:
    def __init__(self, db):
        self.db = db

    def get_last_snapshot(self):
        query = """
        SELECT total_value_by_site
        FROM portfolio_snapshots
        ORDER BY created_at DESC
        LIMIT 1
        """
        res = self.db.execute_query(query)
        return res[0]["total_value_by_site"] if res else None

    def insert_snapshot(
        self,
        gold_weight,
        silver_weight,
        value_by_site,
        percent_change
    ):
        query = """
        INSERT INTO portfolio_snapshots (
            total_gold_weight,
            total_silver_weight,
            total_value_by_site,
            percent_change
        )
        VALUES (
            :gold_weight,
            :silver_weight,
            :value_by_site,
            :percent_change
        )
        """
        self.db.execute_transaction(query, {
            "gold_weight": gold_weight,
            "silver_weight": silver_weight,
            "value_by_site": value_by_site,
            "percent_change": percent_change
        })
