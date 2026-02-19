# Binance Futures Testnet Trading Bot

## Features
- MARKET, LIMIT, STOP orders
- BUY and SELL support
- JSON logging
- Input validation
- Colored CLI output

## Setup

1. Create virtual environment
2. Install requirements:
   pip install -r requirements.txt
3. Create .env file and add API keys

## Usage

MARKET:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

LIMIT:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000

STOP:
python cli.py --symbol BTCUSDT --side BUY --type STOP --quantity 0.001 --price 48000 --stop_price 47000
