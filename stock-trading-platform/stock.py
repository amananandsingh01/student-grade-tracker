from datetime import datetime
from typing import Optional


class Stock:
    """
    Represents a stock in the market.
    Encapsulates stock information and price history.
    """

    def __init__(self, symbol: str, name: str, initial_price: float):
        """
        Initialize a stock.

        Args:
            symbol: Stock ticker symbol (e.g., 'AAPL')
            name: Company name
            initial_price: Initial stock price
        """
        if not symbol or not isinstance(symbol, str):
            raise ValueError("Symbol must be a non-empty string")
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string")
        if initial_price <= 0:
            raise ValueError("Price must be positive")

        self._symbol = symbol.upper()
        self._name = name
        self._current_price = initial_price
        self._previous_price = initial_price
        self._price_history = [(datetime.now(), initial_price)]

    @property
    def symbol(self) -> str:
        """Get stock symbol."""
        return self._symbol

    @property
    def name(self) -> str:
        """Get company name."""
        return self._name

    @property
    def current_price(self) -> float:
        """Get current stock price."""
        return self._current_price

    @property
    def previous_price(self) -> float:
        """Get previous stock price."""
        return self._previous_price

    @property
    def price_history(self) -> list:
        """Get price history."""
        return self._price_history.copy()

    def update_price(self, new_price: float) -> None:
        """
        Update stock price.

        Args:
            new_price: New stock price
        """
        if new_price <= 0:
            raise ValueError("Price must be positive")

        self._previous_price = self._current_price
        self._current_price = new_price
        self._price_history.append((datetime.now(), new_price))

    def get_price_change(self) -> float:
        """Get price change from previous price."""
        return self._current_price - self._previous_price

    def get_price_change_percent(self) -> float:
        """Get price change percentage."""
        if self._previous_price == 0:
            return 0
        return (self.get_price_change() / self._previous_price) * 100

    def __repr__(self) -> str:
        return f"Stock({self._symbol}, ${self._current_price:.2f})"

    def __str__(self) -> str:
        change = self.get_price_change()
        change_percent = self.get_price_change_percent()
        direction = "↑" if change >= 0 else "↓"
        return f"{self._symbol} ({self._name}): ${self._current_price:.2f} {direction} {change:+.2f} ({change_percent:+.2f}%)"

    def to_dict(self) -> dict:
        """Convert stock to dictionary for serialization."""
        return {
            "symbol": self._symbol,
            "name": self._name,
            "current_price": self._current_price,
            "previous_price": self._previous_price,
        }

    @staticmethod
    def from_dict(data: dict) -> "Stock":
        """Create stock from dictionary."""
        stock = Stock(data["symbol"], data["name"], data["current_price"])
        stock._previous_price = data.get("previous_price", data["current_price"])
        return stock
