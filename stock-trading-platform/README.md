# Stock Trading Platform

A comprehensive stock trading simulation platform built with Object-Oriented Programming principles. This application allows users to manage their investment portfolio, execute buy/sell transactions, and track performance over time.

## Features

- **Market Data Display**: Real-time stock prices and market information
- **Buy/Sell Operations**: Execute trades with validation and error handling
- **Portfolio Management**: Track holdings, positions, and asset allocation
- **Performance Tracking**: Monitor portfolio value, returns, and gains/losses
- **Transaction History**: Complete audit trail of all trades
- **Data Persistence**: Save and load portfolio data using JSON
- **User Management**: Support for multiple user accounts

## Project Structure

```
stock-trading-platform/
├─��� main.py                 # Entry point
├── stock.py               # Stock class definition
├── user.py                # User class definition
├── portfolio.py           # Portfolio management
├── transaction.py         # Transaction handling
├── market.py              # Market data simulation
├── data_manager.py        # File I/O and persistence
├── requirements.txt       # Python dependencies
└── data/                  # Data storage directory
    └── portfolios/        # Portfolio JSON files
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## How to Use

1. **Create/Load User Account**: Enter your name to create or load an existing portfolio
2. **View Market Data**: See available stocks and current prices
3. **Execute Trades**: Buy and sell stocks with real-time validation
4. **Monitor Portfolio**: Track your holdings and overall performance
5. **View Transactions**: Review complete transaction history
6. **Save Data**: Automatically persists to JSON files

## Requirements

- Python 3.8+
- No external dependencies required for core functionality

## OOP Design Principles

- **Encapsulation**: Private attributes with public methods
- **Inheritance**: Base classes for reusable functionality
- **Polymorphism**: Flexible transaction handling
- **Single Responsibility**: Each class has a clear purpose
