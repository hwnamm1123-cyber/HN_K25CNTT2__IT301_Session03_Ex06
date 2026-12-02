from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    print()
    print(" CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        after_balances = running_balances(book)
        for tx, bal in zip(book, after_balances):
            print(f"{format_tx(tx)} | số dư {money(bal)}")
    elif choice == "2":
        k_text = input("Số giao dịch: ").strip()
        if not k_text.isdigit() or int(k_text) <= 0:
            print("Số giao dịch phải là số nguyên dương")
            return
        k = int(k_text)
        recent = book[-k:][::-1]
        for tx in recent:
            print(format_tx(tx))
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    kind_text = input("Loại (THU/CHI): ")
    amount_text = input("Số tiền (đồng): ")
    try:
        tx = add_tx(book, kind_text, amount_text)
        print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")
    except ValueError as exc:
        print(f"Lỗi: {exc}")


def report_menu(book):
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ").strip()

    if choice == "1":
        total_thu, total_chi, current_balance = totals(book)
        print(f"Tổng thu: {money(total_thu)}")
        print(f"Tổng chi: {money(total_chi)}")
        print(f"Số dư: {money(current_balance)}")
    elif choice == "2":
        top_3 = top_expenses(book, 3)
        if not top_3:
            print("Chưa có khoản chi nào.")
            return
        for tx in top_3:
            print(format_tx(tx))
    else:
        print("Lựa chọn không hợp lệ")


def benchmark_menu():
    rows = benchmark(SIZES, number=10)
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    prev_ms = None
    for n, ms, size_bytes in rows:
        if prev_ms and prev_ms > 0:
            ratio = ms / prev_ms
            ms_str = f"{ms:.2f} (x{ratio:.1f})"
        else:
            ms_str = f"{ms:.2f}"
        print(f"{n} | {ms_str} | {size_bytes}")
        prev_ms = ms


def main():
    book = make_book()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()
        if choice == "1":
            view_menu(book)
        elif choice == "2":
            add_menu(book)
        elif choice == "3":
            report_menu(book)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()