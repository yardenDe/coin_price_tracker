
def run(db):
    items = [
        ("31887300", 1),
        ("31860300", 1),
        ("31796300", 1),
        ("31896320", 2),
        ("31866300", 1),
        ("31922320", 1),
        ("31935320", 1),
        ("31967320", 1),
        ("71865331", 1),
        ("31980320", 1),
        ("32004320", 1),
        ("33013320", 2),
        ("33019500", 1),
        ("33031311", 1),
        ("33018320", 1),
    ]

    query = """
    INSERT INTO portfolio_items (item_code, quantity)
    VALUES (:item_code, :quantity)
    ON CONFLICT(item_code)
    DO UPDATE SET quantity = quantity + excluded.quantity
    """

    for code, qty in items:
        db.execute_transaction(query, {
            "item_code": code,
            "quantity": qty
        })
