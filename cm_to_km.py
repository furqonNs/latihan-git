def cm_to_km(cm):
    km = cm / 100000
    nilai = int(km) if km.is_integer() else km
    return f"{nilai} km"

if __name__ == "__main__":
    print(cm_to_km(100000))
    