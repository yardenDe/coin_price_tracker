import sys
from db_manager import DB_Manager
from schema import create_tables
from price_repository import PriceRepository
from portfolio_repository import PortfolioRepository
from portfolio_items_repository import PortfolioItemsRepository
from coin_materials_repository import CoinMaterialsRepository
from coin_repository import CoinRepository
from price_fetcher import PriceFetcher
from portfolio_service import PortfolioService
import insert_old


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "prices"

    db = DB_Manager()
    create_tables(db)

    portfolio_items_repo = PortfolioItemsRepository(db)

    if portfolio_items_repo.count_items() == 0:
        insert_old.run(db)

    service = PortfolioService(
        PriceRepository(db),
        PortfolioRepository(db),
        portfolio_items_repo,
        CoinMaterialsRepository(db),
        CoinRepository(db),
        PriceFetcher()
    )

    if mode == "full":
        service.full_update_all_items()
    else:
        service.update_prices_only()


if __name__ == "__main__":
    main()
