import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv


class DB_Manager:
    def __init__(self):
        load_dotenv()
        db_url = os.getenv("DATABASE_URL", "sqlite:///portfolio.db")
        self.engine = create_engine(db_url)

    def execute_transaction(self, query: str, params: dict | None = None):
        with self.engine.begin() as conn:
            return conn.execute(text(query), params or {})

    def execute_query(self, query: str, params: dict | None = None):
        with self.engine.connect() as conn:
            result = conn.execute(text(query), params or {})
            return [dict(row._mapping) for row in result]
