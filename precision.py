from predict import load_thetas, estimate_price
from train import load_data

def compute_r2(kms, prices, theta0, theta1):
    mean = sum(prices) / len(prices)
    sum_model = 0
    sum_mean = 0
    for i in range(len(kms)):
        sum_model += (prices[i] - estimate_price(kms[i], theta0, theta1)) ** 2
        sum_mean += (prices[i] - mean) ** 2
    if sum_mean == 0:
        return 0
    return 1 - sum_model / sum_mean

def main():
    kms, prices = load_data("data.csv")
    if len(kms) == 0:
        return
    theta0, theta1 = load_thetas("thetas.csv")
    r2 = compute_r2(kms, prices, theta0, theta1)
    print(f"Precision (R2) : {r2:.4f}")

if __name__ == "__main__":
    main()