def load_thetas(file):
    try:
        with open(file) as f:
            text = f.read()
        parts = text.split(",")
        return float(parts[0]), float(parts[1])
    except FileNotFoundError:
        return 0, 0
    except (ValueError, IndexError):
        print("Error: invalid file")
        return 0, 0

def estimate_price(mileage, theta0, theta1):
    return theta0 + theta1 * mileage

def main():
    theta0, theta1 = load_thetas("thetas.csv")
    try:
        mileage = float(input("Kilometrage : "))
        if mileage < 0:
            print("Error: positive value needed")
            return
    except ValueError:
        print("Error: numeric value needed")
        return
    price = estimate_price(mileage, theta0, theta1)
    print(f"Estimated price : {price}")


if __name__ == "__main__":
    main()