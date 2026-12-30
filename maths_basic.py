
import numpy as np
import matplotlib.pyplot as plt

# 1. Dot Product
a = np.array([2, 3, 4])
b = np.array([5, 6, 7])

if a.shape == b.shape:
    c = np.dot(a, b)
    print("Dot product:", c)
else:
    print("Dimensions do not match")

# 2. Matrix Multiplication
A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

if A.shape[1] == B.shape[0]:
    C = np.matmul(A, B)
    print("Matrix multiplication:\n", C)
else:
    print("Matrices cannot be multiplied")

# 3. Squared Error
def squared_error(w):
    return (w - 3) ** 2

# 4. Numerical Derivative
w = 5
h = 0.0001

numerical_derivative = (
    squared_error(w + h) - squared_error(w - h)
) / (2 * h)

print("Numerical derivative:", numerical_derivative)

# 5. Analytical Derivative
analytical_derivative = 2 * (w - 3)

print("Analytical derivative:", analytical_derivative)
print("Do they match?",
      np.isclose(numerical_derivative, analytical_derivative))

# 6. Generate values for quadratic plot
w_values = np.linspace(-2, 8, 100)
error_values = squared_error(w_values)

# 7. Gradient Descent
w = 5.0
learning_rate = 0.1
iterations = 20

w_history = [w]

for i in range(iterations):
    gradient = 2 * (w - 3)
    w = w - learning_rate * gradient

    w_history.append(w)

    print(f"Iteration {i + 1}: w = {w:.4f}")

# 8. Plot Gradient Descent
w_history = np.array(w_history)
error_history = squared_error(w_history)

plt.plot(w_values, error_values, label="Squared Error")

plt.scatter(w_history, error_history,
            color="red", label="Gradient Descent Steps")

plt.xlabel("w")
plt.ylabel("Squared Error")
plt.title("Gradient Descent on Quadratic Function")

plt.legend()
plt.grid(True)
plt.show()
