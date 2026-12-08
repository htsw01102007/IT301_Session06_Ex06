"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def add_menu(prices):
    """Chức năng 1: thêm giá đóng cửa phiên mới."""
    raw = input("Giá đóng cửa (đồng): ")
    try:
        session_no = add_price(prices, raw)
        print(f"Đã thêm phiên {session_no}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def recent_menu(prices):
    """Chức năng 2: xem k phiên gần nhất và giá trung bình làm tròn xuống."""
    k_text = input("Số phiên: ").strip()
    try:
        k = int(k_text)
    except ValueError:
        print("Lỗi: Số phiên phải là số nguyên dương")
        return
    if k <= 0:
        print("Lỗi: Số phiên phải là số nguyên dương")
        return
    recent, avg = recent_average(prices, k)
    if avg is None:
        print("Chưa có dữ liệu phiên nào.")
        return
    print(", ".join(money(p) for p in recent))
    print(f"Trung bình {len(recent)} phiên: {money(avg)}")


def trade_menu(prices):
    """Chức năng 3: tìm thời điểm mua bán một lần có lãi cao nhất."""
    result = best_trade(prices)
    if result is None:
        print("Không có cách mua bán nào có lãi.")
    else:
        buy_s, sell_s, profit = result
        print(f"Mua phiên {buy_s}, bán phiên {sell_s}: lãi {money(profit)} mỗi cổ phiếu.")


def benchmark_menu():
    """Chức năng 4: đo thời gian best_trade và getsizeof với n = 50.000, 100.000, 200.000."""
    rows = benchmark(SIZES)
    print("n | best_trade (ms) | getsizeof list giá (byte)")
    prev_ms = None
    for n, ms, size_bytes in rows:
        if prev_ms is None or prev_ms == 0:
            print(f"{n} | {ms:.2f} | {size_bytes}")
        else:
            ratio = ms / prev_ms
            print(f"{n} | {ms:.2f} (x{ratio:.1f}) | {size_bytes}")
        prev_ms = ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            add_menu(prices)
        elif choice == "2":
            recent_menu(prices)
        elif choice == "3":
            trade_menu(prices)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
