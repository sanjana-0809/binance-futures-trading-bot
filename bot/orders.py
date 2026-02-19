from bot.logging_config import setup_logger
from bot.exceptions import OrderExecutionError

logger = setup_logger()


def create_order(client, symbol, side, order_type,
                 quantity, price=None, stop_price=None):

    try:
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        if order_type == "STOP":
            params["price"] = price
            params["stopPrice"] = stop_price
            params["timeInForce"] = "GTC"

        logger.info(f"Sending order: {params}")

        response = client.place_order(**params)

        logger.info(f"Order response: {response}")

        return response

    except Exception as e:
        logger.error(f"Order failed: {str(e)}")
        raise OrderExecutionError(str(e))
