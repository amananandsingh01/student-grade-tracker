import random
from typing import Dict, Optional
from stock import Stock


class Market:
    """
    Simulates a stock market with multiple stocks.
    Manages available stocks and price fluctuations.
    """

    def __init__(self):
        """Initialize the market with predefined stocks."""
        self._stocks: Dict[str, Stock] = {}
        self._initialize_market()

    def _initialize_market(self) -> None:
        """Initialize market with sample stocks."""
        stocks_data = [
            ("AAPL", "Apple Inc.", 150.25),
            ("GOOGL", "Alphabet Inc.", 140.80),
            ("MSFT", "Microsoft Corporation", 380.50),
            ("AMZN", "Amazon.com Inc.", 165.42),
            ("TSLA", "Tesla Inc.", 240.15),
            ("META", "Meta Platforms Inc.", 305.20),
            ("NFLX", "Netflix Inc.", 445.80),
            ("NVIDIA", "NVIDIA Corporation", 875.30),
            ("JPM", "JPMorgan Chase", 185.65),
            ("V", "Visa Inc.", 265.40),
        ]

        for symbol, name, price in stocks_data:
            self._stocks[symbol] = Stock(symbol, name, price)

    @property
    def stocks(self) -> Dict[str, Stock]:
        """Get all available stocks."""
        return self._stocks.copy()

    def get_stock(self, symbol: str) -> Optional[Stock]:
        """
        Get a specific stock by symbol.

        Args:
            symbol: Stock ticker symbol

        Returns:
            Stock object or None if not found
        """
        return self._stocks.get(symbol.upper())

    def is_stock_available(self, symbol: str) -> bool:
        """
        Check if a stock is available in the market.

        Args:
            symbol: Stock ticker symbol

        Returns:
            True if stock exists
        """
        return symbol.upper() in self._stocks

    def simulate_price_change(self) -> None:
        """
        Simulate random price changes for all stocks.
        Mimics real market fluctuations.
        """
        for stock in self._stocks.values():
            # Generate random change between -5% and +5%
            change_percent = random.uniform(-0.05, 0.05)
            new_price = stock.current_price * (1 + change_percent)
            stock.update_price(round(new_price, 2))

    def get_all_stocks_summary(self) -> str:
        """
        Get formatted summary of all stocks.

        Returns:
            Formatted string with all stock information
        """
        summary = "\n" + "=" * 100 + "\n"
        summary += "MARKET DATA\n"
        summary += "=" * 100 + "\n"
        for stock in sorted(self._stocks.values(), key=lambda s: s.symbol):
            summary += f"{str(stock)}\n"
        summary += "=" * 100 + "\n"
        return summary

    def __repr__(self) -> str:
        return f"Market({len(self._stocks)} stocks)"
