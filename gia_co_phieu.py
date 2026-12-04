import sys
import timeit

SAMPLE = [
    97500, 98200, 96800, 95400, 99100,
    101300, 100200, 102800, 101900, 103500
]


def make_prices():
    return SAMPLE[:]


def make_big_prices(n):
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    try:
        price = int(text)
    except ValueError:
        raise ValueError(
            "Giá phải là số nguyên từ 1.000 đến 10.000.000"
        )

    if price < 1000 or price > 10000000:
        raise ValueError(
            "Giá phải là số nguyên từ 1.000 đến 10.000.000"
        )

    prices.append(price)
    return len(prices)


def recent_average(prices, k):
    if k <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")

    if not prices:
        return [], None

    k = min(k, len(prices))
    recent = prices[-k:]
    average = sum(recent) // len(recent)

    return recent, average


def best_trade(prices):
    if len(prices) < 2:
        return None

    min_price = prices[0]
    min_session = 1

    best_profit = 0
    best_buy = 0
    best_sell = 0

    for i in range(1, len(prices)):
        price = prices[i]

        # Tính lãi nếu bán ở phiên hiện tại
        profit = price - min_price

        # Chỉ cập nhật khi lãi lớn hơn
        if profit > best_profit:
            best_profit = profit
            best_buy = min_session
            best_sell = i + 1

        # Cập nhật giá mua thấp nhất
        if price < min_price:
            min_price = price
            min_session = i + 1

    if best_profit == 0:
        return None

    return best_buy, best_sell, best_profit


def benchmark(sizes, number=5):
    results = []

    for n in sizes:
        prices = make_big_prices(n)

        # Đo thời gian trung bình của một lần chạy
        elapsed = timeit.timeit(
            lambda: best_trade(prices),
            number=number
        )

        ms = elapsed / number * 1000

        # Đo kích thước của list
        size = sys.getsizeof(prices)

        results.append((n, ms, size))

    return results