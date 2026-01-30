class PortfolioItemsRepository:
    def __init__(self, db):
        self.db = db

    def get_all(self):
        query = "SELECT item_code, quantity FROM portfolio_items"
        return self.db.execute_query(query)

    def insert_or_add(self, item_code: str, quantity: int):
        query = """
        INSERT INTO portfolio_items (item_code, quantity)
        VALUES (:item_code, :quantity)
        ON CONFLICT(item_code)
        DO UPDATE SET quantity = quantity + excluded.quantity
        """
        self.db.execute_transaction(query, {
            "item_code": item_code,
            "quantity": quantity
        })

    def count_items(self):
        query = "SELECT COUNT(*) as cnt FROM portfolio_items"
        rows = self.db.execute_query(query)
        return rows[0]["cnt"]
