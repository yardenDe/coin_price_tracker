def create_tables(db):
    create_coins_table(db)
    create_coin_prices_table(db)
    create_coin_materials_table(db)
    create_portfolio_items_table(db)
    create_portfolio_snapshots_table(db)


def create_coins_table(db):
    query = """
    CREATE TABLE IF NOT EXISTS coins (
        item_code TEXT PRIMARY KEY,
        name TEXT,
        metal TEXT,
        weight_grams REAL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );
    """
    db.execute_transaction(query)


def create_coin_prices_table(db):
    query = """
    CREATE TABLE IF NOT EXISTS coin_prices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_code TEXT NOT NULL,
        price INTEGER NOT NULL,
        fetched_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (item_code) REFERENCES coins(item_code)
    );
    """
    db.execute_transaction(query)


def create_coin_materials_table(db):
    query = """
    CREATE TABLE IF NOT EXISTS coin_materials (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_code TEXT NOT NULL,
        metal TEXT NOT NULL,
        weight_grams REAL NOT NULL,
        FOREIGN KEY (item_code) REFERENCES coins(item_code),
        UNIQUE (item_code, metal)
    );
    """
    db.execute_transaction(query)


def create_portfolio_items_table(db):
    query = """
    CREATE TABLE IF NOT EXISTS portfolio_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_code TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        FOREIGN KEY (item_code) REFERENCES coins(item_code),
        UNIQUE (item_code)
    );
    """
    db.execute_transaction(query)


def create_portfolio_snapshots_table(db):
    query = """
    CREATE TABLE IF NOT EXISTS portfolio_snapshots (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        total_gold_weight REAL,
        total_silver_weight REAL,
        total_value_by_weight INTEGER,
        total_value_by_site INTEGER,
        percent_change REAL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );
    """
    db.execute_transaction(query)
