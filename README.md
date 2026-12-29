# ft_linear_regression

Predict the price of a car from its mileage, using a linear regression trained with gradient descent.

## Installation

Python 3 and matplotlib are required:

```bash
pip install matplotlib
```

Or, on Debian/Ubuntu:

```bash
sudo apt install python3-matplotlib
```

## Usage

```bash
python3 train.py      # trains the model, saves thetas.csv and displays the graph
python3 predict.py    # asks for a mileage and prints the estimated price
python3 precision.py  # prints the precision of the model (R²)
```

Run `train.py` first: without `thetas.csv`, both thetas are 0 and so is the estimated price.

## How it works

The model is a straight line:

```
price = theta0 + theta1 * mileage
```

At each iteration, both thetas are updated simultaneously to reduce the error:

```
theta0 -= learning_rate * mean(estimated price - real price)
theta1 -= learning_rate * mean((estimated price - real price) * mileage)
```

During training, mileages are divided by their maximum so that the gradient descent converges. `theta1` is then scaled back to the original unit.
