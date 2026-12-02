import sys
import timeit

OPENING = 2000000        
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    total_thu, total_chi, current_balance = totals(book)
    return current_balance


def running_balances(book):
    balances = []
    current = OPENING
    for tx in book:
        kind = tx[1]
        amount = tx[2]
        if kind == "THU":
            current += amount
        elif kind == "CHI":
            current -= amount
        balances.append(current)
    return balances


def next_code(book):
    seq = len(book) + 1
    return f"GD{seq:03d}"


def add_tx(book, kind_text, amount_text):
    kind = str(kind_text).strip().upper()
    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")

    raw_amount = str(amount_text).strip()
    if not raw_amount.isdigit():
        raise ValueError("Số tiền phải là số nguyên dương")

    amount = int(raw_amount)
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    current_balance = balance(book)
    if kind == "CHI" and amount > current_balance:
        raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(current_balance)}")

    tx = [next_code(book), kind, amount]
    book.append(tx)
    return tx


def totals(book):
    total_thu = 0
    total_chi = 0
    for tx in book:
        kind = tx[1]
        amount = tx[2]
        if kind == "THU":
            total_thu += amount
        elif kind == "CHI":
            total_chi += amount
    final_balance = OPENING + total_thu - total_chi
    return total_thu, total_chi, final_balance


def top_expenses(book, k):
    if k <= 0:
        return []
    expenses = [tx[:] for tx in book if tx[1] == "CHI"]
    expenses.sort(key=lambda tx: tx[2], reverse=True)
    return expenses[:k]


def benchmark(sizes, number=10):
    results = []
    runs = number if number > 0 else 1
    for n in sizes:
        big_book = make_big_book(n)
        total_seconds = timeit.timeit(lambda: balance(big_book), number=runs)
        avg_ms = (total_seconds / runs) * 1000
        size_bytes = sys.getsizeof(big_book)
        results.append((n, avg_ms, size_bytes))
    return results