from typing import Dict, List
from transaction import Transaction, TransactionType
from stock import Stock


class Portfolio:
    """
    Manages a user's stock portfolio.
    Tracks holdings, transactions, and performance metrics.
    """

    def __init__(self):
        """Initialize an empty portfolio."""
        self._holdings: Dict[str, int] = {}  # symbol -> quantity
        self._transactions: List[Transaction] = []
        self._cash_balance = 10000.0  # Initial cash

    @property
    def holdings(self) -> Dict[str, int]:
        """Get current holdings."""
        return self._holdings.copy()

    @property
    def cash_balance(self) -> float:
        """Get available cash."""
        return self._cash_balance

    @property
    def transactions(self) -> List[Transaction]:
        """Get transaction history."""
        return self._transactions.copy()

    def buy_stock(self, stock: Stock, quantity: int) -> bool:
        """
        Buy shares of a stock.

        Args:
            stock: Stock object to buy
            quantity: Number of shares to buy

        Returns:
            True if successful, False otherwise
        """
        if quantity <= 0:
            print("❌ Error: Quantity must be positive")
            return False

        total_cost = stock.current_price * quantity

        if total_cost > self._cash_balance:
            print(f"❌ Error: Insufficient funds. Need ${total_cost:.2f}, have ${self._cash_balance:.2f}")
            return False

        # Process transaction
        self._cash_balance -= total_cost
        symbol = stock.symbol
        self._holdings[symbol] = self._holdings.get(symbol, 0) + quantity
        transaction = Transaction(
            TransactionType.BUY, symbol, quantity, stock.current_price
        )
        self._transactions.append(transaction)

        print(f"✓ Successfully bought {quantity} shares of {symbol} at ${stock.current_price:.2f}")
        return True

    def sell_stock(self, stock: Stock, quantity: int) -> bool:
        """
        Sell shares of a stock.

        Args:
            stock: Stock object to sell
            quantity: Number of shares to sell

        Returns:
            True if successful, False otherwise
        """
        if quantity <= 0:
            print("❌ Error: Quantity must be positive")
            return False

        symbol = stock.symbol

        if symbol not in self._holdings or self._holdings[symbol] < quantity:
            owned = self._holdings.get(symbol, 0)
            print(f"❌ Error: You don't own enough shares. Own {owned}, trying to sell {quantity}")
            return False

        # Process transaction
        revenue = stock.current_price * quantity
        self._cash_balance += revenue
        self._holdings[symbol] -= quantity

        if self._holdings[symbol] == 0:
            del self._holdings[symbol]

        transaction = Transaction(
            TransactionType.SELL, symbol, quantity, stock.current_price
        )
        self._transactions.append(transaction)

        print(f"✓ Successfully sold {quantity} shares of {symbol} at ${stock.current_price:.2f}")
        return True

    def get_holding_quantity(self, symbol: str) -> int:
        """
        Get quantity of shares held for a symbol.

        Args:
            symbol: Stock ticker symbol

        Returns:
            Number of shares held
        """
        return self._holdings.get(symbol.upper(), 0)

    def get_portfolio_value(self, market) -> float:
        """
        Calculate total portfolio value (stocks + cash).

        Args:
            market: Market object with current prices

        Returns:
            Total portfolio value
        """
        stocks_value = 0
        for symbol, quantity in self._holdings.items():
            stock = market.get_stock(symbol)
            if stock:
                stocks_value += stock.current_price * quantity
        return stocks_value + self._cash_balance

    def get_holdings_value(self, market) -> float:
        """
        Calculate total value of stock holdings.

        Args:
            market: Market object with current prices

        Returns:
            Total holdings value
        """
        total = 0
        for symbol, quantity in self._holdings.items():
            stock = market.get_stock(symbol)
            if stock:
                total += stock.current_price * quantity
        return total

    def get_portfolio_summary(self, market) -> str:
        """
        Get detailed portfolio summary.

        Args:
            market: Market object with current prices

        Returns:
            Formatted portfolio summary
        """
        summary = "\n" + "=" * 100 + "\n"
        summary += "PORTFOLIO SUMMARY\n"
        summary += "=" * 100 + "\n"

        if not self._holdings:
            summary += "No stocks held\n"
        else:
            summary += f"{'Symbol':<8} {'Quantity':<12} {'Price':<12} {'Value':<15} {'Gain/Loss':<15}\n"
            summary += "-" * 100 + "\n"

            for symbol, quantity in sorted(self._holdings.items()):
                stock = market.get_stock(symbol)
                if stock:
                    current_value = stock.current_price * quantity

                    # Calculate gain/loss (simplified - based on average buy price)
                    buy_transactions = [
                        t
                        for t in self._transactions
                        if t.stock_symbol == symbol
                        and t.transaction_type == TransactionType.BUY
                    ]
                    if buy_transactions:
                        avg_buy_price = sum(
                            t.price_per_share * t.quantity for t in buy_transactions
                        ) / sum(t.quantity for t in buy_transactions)
                        gain_loss = (stock.current_price - avg_buy_price) * quantity
                    else:
                        gain_loss = 0

                    summary += (
                        f"{symbol:<8} {quantity:<12} ${stock.current_price:<11.2f} "
                        f"${current_value:<14.2f} ${gain_loss:>14.2f}\n"
                    )

        summary += "-" * 100 + "\n"
        summary += f"Holdings Value: ${self.get_holdings_value(market):>10.2f}\n"
        summary += f"Cash Balance:   ${self._cash_balance:>10.2f}\n"
        summary += f"Total Value:    ${self.get_portfolio_value(market):>10.2f}\n"
        summary += "=" * 100 + "\n"

        return summary

    def to_dict(self) -> dict:
        """Convert portfolio to dictionary for serialization."""
        return {
            "holdings": self._holdings,
            "cash_balance": self._cash_balance,
            "transactions": [t.to_dict() for t in self._transactions],
        }

    @staticmethod
    def from_dict(data: dict) -> "Portfolio":
        """Create portfolio from dictionary."""
        portfolio = Portfolio()
        portfolio._holdings = data.get("holdings", {})
        portfolio._cash_balance = data.get("cash_balance", 10000.0)
        portfolio._transactions = [
            Transaction.from_dict(t) for t in data.get("transactions", [])
        ]
        return portfolio
