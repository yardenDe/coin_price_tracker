class PriceRepository:
    def __init__(self, db):
        self.db = db

    def get_last_price(self, item_code: str):
        query = """
        SELECT price
        FROM coin_prices
        WHERE item_code = :item_code
        ORDER BY fetched_at DESC
        LIMIT 1
        """
        rows = self.db.execute_query(query, {"item_code": item_code})
        return rows[0]["price"] if rows else None

    def insert_price_if_changed(self, item_code: str, price: int):
        last_price = self.get_last_price(item_code)
        if last_price == price:
            return False

        query = """
        INSERT INTO coin_prices (item_code, price)
        VALUES (:item_code, :price)
        """
        self.db.execute_transaction(query, {
            "item_code": item_code,
            "price": price
        })
        return True
