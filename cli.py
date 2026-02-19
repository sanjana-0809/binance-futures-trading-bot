import argparse
from colorama import init, Fore
from bot.client import BinanceFuturesClient
from bot.orders import create_order
from bot.validators import *
from bot.exceptions import ValidationError, OrderExecutionError

init(autoreset=True)


def main():
    parser = argparse.ArgumentParser(
        description="🚀 Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)

    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
        stop_price = validate_stop_price(args.stop_price, order_type)

        print(Fore.CYAN + "\n📋 Order Summary")
        print(Fore.WHITE + f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")
        if stop_price:
            print(f"Stop Price: {stop_price}")

        client = BinanceFuturesClient()

        response = create_order(
            client,
            symbol,
            side,
            order_type,
            quantity,
            price,
            stop_price
        )

        print(Fore.GREEN + "\n✅ Order Successful")
        print(Fore.YELLOW + "\n📦 Response")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice')}")

    except ValidationError as ve:
        print(Fore.RED + f"\n❌ Validation Error: {ve}")
    except OrderExecutionError as oe:
        print(Fore.RED + f"\n❌ API Error: {oe}")
    except Exception as e:
        print(Fore.RED + f"\n❌ Unexpected Error: {e}")


if __name__ == "__main__":
    main()
