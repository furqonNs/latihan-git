def is_odd(n):
    return n % 2 != 0

def format_rupiah(amount):
    formatted = f"{amount:,.0f}".replace(",", ".")
    return f"Rp. {formatted},00"

if __name__ == "__main__":
    print(is_odd(5))
    print(is_odd(4))
    print(format_rupiah(1000))