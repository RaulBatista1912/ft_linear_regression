import matplotlib.pyplot as plt
from predict import estimate_price

def load_data(file):
    kms = []
    prices = []
    try:
        with open(file) as f:
            next(f, None)
            for line in f:
                parts = line.split(",")
                kms.append(float(parts[0]))
                prices.append(float(parts[1]))
    except FileNotFoundError:
        print("Error: file not found")
        return [], []
    except(ValueError, IndexError):
        print("Error: invalid file")
        return [], []
    return kms, prices


def compute_gradients(xs, prices, theta0, theta1):
    sum0, sum1 = 0, 0
    m = len(xs)
    for i in range(m):
        error = estimate_price(xs[i], theta0, theta1) - prices[i]
        sum0 += error
        sum1 += error * xs[i]
    return sum0 / m, sum1 / m

def train(xs, prices):
    theta0, theta1 = 0, 0
    learning_rate = 0.5
    for _ in range(1000):
        grad0, grad1 = compute_gradients(xs, prices, theta0, theta1)
        tmp0 = learning_rate * grad0
        tmp1 = learning_rate * grad1
        theta0 = theta0 - tmp0
        theta1 = theta1 - tmp1
    return theta0, theta1

def save_thetas(file, theta0, theta1):
    try:
        with open(file, "w") as f:
            f.write(f"{theta0},{theta1}")
    except OSError:
        print("Error: cannot write file")

def main():
    kms, prices = load_data("data.csv")
    if len(kms) == 0:
        return
    km_max = max(kms)
    xs = []
    for km in kms:
        xs.append(km / km_max)
    theta0, theta1 = train(xs, prices)
    theta1 = theta1 / km_max
    save_thetas("thetas.csv", theta0, theta1)
    print(theta0, theta1)
    plt.scatter(kms, prices)
    plt.xlabel("Kilometrage")
    plt.ylabel("Prix")
    line = []
    for km in kms:
        line.append(estimate_price(km, theta0, theta1))
    plt.plot(kms, line, color="red")
    plt.show()

if __name__ == "__main__":
    main()