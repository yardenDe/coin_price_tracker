class CoinRepository:
    def __init__(self, db):
        self.db = db

    def upsert_coin(self, item_code: str, name: str):
        query = """
        INSERT INTO coins (item_code, name)
        VALUES (:item_code, :name)
        ON CONFLICT(item_code)
        DO UPDATE SET name = excluded.name
        """
        self.db.execute_transaction(query, {
            "item_code": item_code,
            "name": name
        })
