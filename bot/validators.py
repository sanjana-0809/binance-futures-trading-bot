from bot.exceptions import ValidationError


def validate_symbol(symbol: str):
    if not symbol or not symbol.endswith("USDT"):
        raise ValidationError("Symbol must be like BTCUSDT")
    return symbol.upper()


def validate_side(side: str):
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValidationError("Side must be BUY or SELL")
    return side


def validate_order_type(order_type: str):
    order_type = order_type.upper()
    allowed = ["MARKET", "LIMIT", "STOP"]
    if order_type not in allowed:
        raise ValidationError(f"Order type must be one of {allowed}")
    return order_type


def validate_quantity(quantity: float):
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than 0")
    return quantity


def validate_price(price, order_type):
    if order_type in ["LIMIT", "STOP"] and price is None:
        raise ValidationError(f"Price required for {order_type}")
    return price


def validate_stop_price(stop_price, order_type):
    if order_type == "STOP" and stop_price is None:
        raise ValidationError("Stop price required for STOP order")
    return stop_price
