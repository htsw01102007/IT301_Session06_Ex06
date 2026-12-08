"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    try:
        price = int(text.strip())
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    if price < 1000 or price > 10000000:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    prices.append(price)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if not prices or k <= 0:
        return [], None
    recent = prices[:] if k >= len(prices) else prices[-k:]
    avg = sum(recent) // len(recent)
    return recent, avg


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    # Duyệt 1 lượt giữ giá thấp nhất từ đầu đến hiện tại -> thời gian O(n), bộ nhớ phụ O(1).
    if len(prices) < 2:
        return None

    min_price = prices[0]
    min_session = 1
    best_profit = 0
    best_result = None

    for idx in range(1, len(prices)):
        price = prices[idx]
        session = idx + 1
        profit = price - min_price
        # Dùng > nghiêm ngặt để giữ phiên bán sớm nhất khi cùng mức lãi.
        if profit > best_profit:
            best_profit = profit
            best_result = (min_session, session, profit)
        # Dùng < nghiêm ngặt để giữ phiên mua sớm nhất khi cùng mức giá đáy.
        if price < min_price:
            min_price = price
            min_session = session

    return best_result


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    rows = []
    for n in sizes:
        big_prices = make_big_prices(n)
        ms = (timeit.timeit(lambda: best_trade(big_prices), number=number) / number) * 1000
        size_bytes = sys.getsizeof(big_prices)
        rows.append((n, ms, size_bytes))
    return rows
