from gia_co_phieu import (
    make_prices,
    money,
    add_price,
    recent_average,
    best_trade,
    benchmark
)

SIZES = (50000, 100000, 200000)


def show_menu():
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    prices = make_prices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            match choice:
                case "1":
                    text = input("Giá đóng cửa (đồng): ")
                    session = add_price(prices, text)

                    print(f"Đã thêm phiên {session}.")

                case "2":
                    text = input("Số phiên: ")

                    try:
                        k = int(text)
                    except ValueError:
                        raise ValueError(
                            "Số phiên phải là số nguyên dương"
                        )

                    if k <= 0:
                        raise ValueError(
                            "Số phiên phải là số nguyên dương"
                        )

                    recent, average = recent_average(prices, k)

                    if not recent:
                        print("Chưa có phiên nào.")
                    else:
                        print(", ".join(money(p) for p in recent))
                        print(
                            f"Trung bình {len(recent)} phiên: "
                            f"{money(average)}"
                        )

                case "3":
                    result = best_trade(prices)

                    if result is None:
                        print("Không có cách mua bán nào có lãi.")
                    else:
                        buy, sell, profit = result

                        print(
                            f"Mua phiên {buy}, bán phiên {sell}: "
                            f"lãi {money(profit)} mỗi cổ phiếu."
                        )

                case "4":
                    rows = benchmark(SIZES)

                    print(
                        "n | best_trade (ms) | "
                        "getsizeof list giá (byte)"
                    )

                    previous_ms = None

                    for n, ms, size in rows:
                        if previous_ms is None:
                            print(f"{n} | {ms:.2f} | {size}")
                        else:
                            ratio = ms / previous_ms

                            print(
                                f"{n} | {ms:.2f} "
                                f"(x{ratio:.1f}) | {size}"
                            )

                        previous_ms = ms

                case "5":
                    print(
                        "Lưu ý: số liệu chỉ để học, "
                        "không phải khuyến nghị đầu tư. Tạm biệt!"
                    )
                    break

                case _:
                    print(
                        "Lựa chọn không hợp lệ, "
                        "vui lòng nhập số từ 1 đến 5."
                    )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()