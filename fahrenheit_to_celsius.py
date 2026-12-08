def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

if __name__ == "__main__":
    suhu_f = float(input("Masukkan suhu dalam Fahrenheit: "))
    suhu_c = fahrenheit_to_celsius(suhu_f)
    print(f"{suhu_f}°F = {suhu_c:.2f}°C")