from datetime import datetime
from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from stock import Stock


class TransactionType(Enum):
    """Enumeration for transaction types."""
    BUY = "BUY"
    SELL = "SELL"


class Transaction:
    """
    Represents a buy or sell transaction.
    Records transaction details for audit and analysis.
    """

    def __init__(
        self,
        transaction_type: TransactionType,
        stock_symbol: str,
        quantity: int,
        price_per_share: float,
        timestamp: datetime = None,
    ):
        """
        Initialize a transaction.

        Args:
            transaction_type: BUY or SELL
            stock_symbol: Stock ticker symbol
            quantity: Number of shares
            price_per_share: Price per share at transaction time
            timestamp: Transaction timestamp (default: now)
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if price_per_share <= 0:
            raise ValueError("Price must be positive")

        self._type = transaction_type
        self._stock_symbol = stock_symbol.upper()
        self._quantity = quantity
        self._price_per_share = price_per_share
        self._timestamp = timestamp or datetime.now()

    @property
    def transaction_type(self) -> TransactionType:
        """Get transaction type."""
        return self._type

    @property
    def stock_symbol(self) -> str:
        """Get stock symbol."""
        return self._stock_symbol

    @property
    def quantity(self) -> int:
        """Get quantity."""
        return self._quantity

    @property
    def price_per_share(self) -> float:
        """Get price per share."""
        return self._price_per_share

    @property
    def timestamp(self) -> datetime:
        """Get transaction timestamp."""
        return self._timestamp

    def get_total_value(self) -> float:
        """Calculate total transaction value."""
        return self._quantity * self._price_per_share

    def __repr__(self) -> str:
        return f"Transaction({self._type.value}, {self._stock_symbol}, {self._quantity}, ${self._price_per_share:.2f})"

    def __str__(self) -> str:
        total = self.get_total_value()
        return (
            f"{self._type.value:4} | {self._stock_symbol:6} | "
            f"{self._quantity:5} shares @ ${self._price_per_share:8.2f} = ${total:10.2f} | "
            f"{self._timestamp.strftime('%Y-%m-%d %H:%M:%S')}"
        )

    def to_dict(self) -> dict:
        """Convert transaction to dictionary for serialization."""
        return {
            "type": self._type.value,
            "symbol": self._stock_symbol,
            "quantity": self._quantity,
            "price_per_share": self._price_per_share,
            "timestamp": self._timestamp.isoformat(),
        }

    @staticmethod
    def from_dict(data: dict) -> "Transaction":
        """Create transaction from dictionary."""
        return Transaction(
            TransactionType[data["type"]],
            data["symbol"],
            data["quantity"],
            data["price_per_share"],
            datetime.fromisoformat(data["timestamp"]),
        )
