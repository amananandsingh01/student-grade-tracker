#!/usr/bin/env python3
"""
Stock Trading Platform - Main Application
A comprehensive stock trading simulation with OOP design.
"""

from market import Market
from user import User
from data_manager import DataManager


class TradingApp:
    """
    Main application class for the stock trading platform.
    Orchestrates user interaction and trading operations.
    """

    def __init__(self):
        """Initialize the trading application."""
        self.market = Market()
        self.data_manager = DataManager()
        self.current_user = None

    def display_menu(self) -> None:
        """Display main menu."""
        print("\n" + "=" * 100)
        print("STOCK TRADING PLATFORM")
        print("=" * 100)
        print("1. Load/Create User Account")
        print("2. View Market Data")
        print("3. View Portfolio")
        print("4. Buy Stock")
        print("5. Sell Stock")
        print("6. View Transaction History")
        print("7. Simulate Market Changes")
        print("8. Save Portfolio")
        print("9. Switch User")
        print("10. List All Users")
        print("11. Delete User")
        print("0. Exit")
        print("=" * 100)

    def load_or_create_user(self) -> None:
        """Load existing or create new user."""
        print("\n--- User Management ---")
        name = input("Enter username: ").strip()
        if not name:
            print("❌ Username cannot be empty")
            return

        user_id = name.lower().replace(" ", "_")

        if self.data_manager.user_exists(user_id):
            user = self.data_manager.load_user(user_id)
            if user:
                self.current_user = user
                print(f"✓ Loaded existing user: {user.name}")
            else:
                print("❌ Failed to load user")
        else:
            user = User(name)
            self.current_user = user
            self.data_manager.save_user(user)
            print(f"✓ Created new user: {user.name}")

    def view_market_data(self) -> None:
        """Display current market data."""
        print(self.market.get_all_stocks_summary())

    def view_portfolio(self) -> None:
        """Display user's portfolio."""
        if not self.current_user:
            print("❌ Please load/create a user first")
            return
        print(self.current_user.portfolio.get_portfolio_summary(self.market))

    def buy_stock(self) -> None:
        """Execute a buy operation."""
        if not self.current_user:
            print("❌ Please load/create a user first")
            return

        print("\n--- Buy Stock ---")
        symbol = input("Enter stock symbol (or 'list' to see all): ").strip().upper()

        if symbol == "LIST":
            self.view_market_data()
            return

        stock = self.market.get_stock(symbol)
        if not stock:
            print(f"❌ Stock {symbol} not found in market")
            return

        try:
            quantity = int(input(f"Enter quantity to buy: "))
            self.current_user.portfolio.buy_stock(stock, quantity)
        except ValueError:
            print("❌ Invalid quantity entered")

    def sell_stock(self) -> None:
        """Execute a sell operation."""
        if not self.current_user:
            print("❌ Please load/create a user first")
            return

        if not self.current_user.portfolio.holdings:
            print("❌ You don't own any stocks")
            return

        print("\n--- Sell Stock ---")
        symbol = input("Enter stock symbol: ").strip().upper()

        stock = self.market.get_stock(symbol)
        if not stock:
            print(f"❌ Stock {symbol} not found in market")
            return

        try:
            quantity = int(input(f"Enter quantity to sell: "))
            self.current_user.portfolio.sell_stock(stock, quantity)
        except ValueError:
            print("❌ Invalid quantity entered")

    def view_transaction_history(self) -> None:
        """Display transaction history."""
        if not self.current_user:
            print("❌ Please load/create a user first")
            return

        transactions = self.current_user.portfolio.transactions
        if not transactions:
            print("\nNo transactions yet")
            return

        print("\n" + "=" * 100)
        print("TRANSACTION HISTORY")
        print("=" * 100)
        for transaction in transactions:
            print(str(transaction))
        print("=" * 100)

    def simulate_market_changes(self) -> None:
        """Simulate random market price changes."""
        print("\nSimulating market changes...")
        self.market.simulate_price_change()
        print("✓ Market prices updated")
        if self.current_user:
            old_value = self.current_user.portfolio.get_portfolio_value(self.market)
            print(f"Current portfolio value: ${old_value:.2f}")

    def save_portfolio(self) -> None:
        """Save current user's portfolio."""
        if not self.current_user:
            print("❌ Please load/create a user first")
            return

        if self.data_manager.save_user(self.current_user):
            print(f"✓ Portfolio saved for {self.current_user.name}")
        else:
            print("❌ Failed to save portfolio")

    def switch_user(self) -> None:
        """Switch to a different user."""
        if self.current_user:
            print(f"Saving {self.current_user.name}'s portfolio...")
            self.data_manager.save_user(self.current_user)
        self.load_or_create_user()

    def list_users(self) -> None:
        """List all saved users."""
        users = self.data_manager.list_users()
        if not users:
            print("\nNo saved users found")
        else:
            print("\nSaved Users:")
            for i, user_id in enumerate(users, 1):
                marker = " <- Current" if self.current_user and self.current_user.user_id == user_id else ""
                print(f"{i}. {user_id}{marker}")

    def delete_user(self) -> None:
        """Delete a user account."""
        print("\n--- Delete User ---")
        user_id = input("Enter username to delete: ").strip().lower().replace(" ", "_")

        if self.current_user and self.current_user.user_id == user_id:
            print("❌ Cannot delete the currently loaded user")
            return

        if not self.data_manager.user_exists(user_id):
            print("❌ User not found")
            return

        confirm = input(f"Are you sure you want to delete {user_id}? (yes/no): ").strip().lower()
        if confirm == "yes":
            if self.data_manager.delete_user(user_id):
                print(f"✓ User {user_id} deleted")
            else:
                print("❌ Failed to delete user")
        else:
            print("Deletion cancelled")

    def run(self) -> None:
        """Main application loop."""
        print("\nWelcome to Stock Trading Platform!")

        while True:
            self.display_menu()
            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self.load_or_create_user()
            elif choice == "2":
                self.view_market_data()
            elif choice == "3":
                self.view_portfolio()
            elif choice == "4":
                self.buy_stock()
            elif choice == "5":
                self.sell_stock()
            elif choice == "6":
                self.view_transaction_history()
            elif choice == "7":
                self.simulate_market_changes()
            elif choice == "8":
                self.save_portfolio()
            elif choice == "9":
                self.switch_user()
            elif choice == "10":
                self.list_users()
            elif choice == "11":
                self.delete_user()
            elif choice == "0":
                if self.current_user:
                    print(f"Saving {self.current_user.name}'s portfolio...")
                    self.data_manager.save_user(self.current_user)
                print("\nThank you for using Stock Trading Platform!")
                break
            else:
                print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    app = TradingApp()
    app.run()
