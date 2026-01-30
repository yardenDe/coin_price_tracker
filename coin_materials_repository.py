class CoinMaterialsRepository:
    def __init__(self, db):
        self.db = db

    def get_all_by_item(self, item_code: str):
        query = """
        SELECT metal, weight_grams
        FROM coin_materials
        WHERE item_code = :item_code
        """
        return self.db.execute_query(query, {"item_code": item_code})

    def replace_materials(self, item_code: str, materials: list[dict]):
        delete_query = """
        DELETE FROM coin_materials
        WHERE item_code = :item_code
        """
        self.db.execute_transaction(delete_query, {"item_code": item_code})

        insert_query = """
        INSERT INTO coin_materials (item_code, metal, weight_grams)
        VALUES (:item_code, :metal, :weight_grams)
        """

        for m in materials:
            self.db.execute_transaction(insert_query, {
                "item_code": item_code,
                "metal": m["metal"],
                "weight_grams": m["weight_grams"]
            })
