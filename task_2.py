import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi


def f(x):
    return x ** 2


def monte_carlo_integral(func, a, b, num_points=100000):
    xs = np.linspace(a, b, 1000)
    y_max = float(np.max(func(xs)))

    x_rand = np.random.uniform(a, b, num_points)
    y_rand = np.random.uniform(0, y_max, num_points)

    under_curve = np.sum(y_rand <= func(x_rand))
    rect_area = (b - a) * y_max
    return (under_curve / num_points) * rect_area


def main():
    a = 0  # нижня межа
    b = 2  # верхня межа

    mc_result = monte_carlo_integral(f, a, b, num_points=1000000)

    quad_result, quad_error = spi.quad(f, a, b)

    print(f"Монте-Карло {mc_result} {abs(mc_result - quad_result):.3f}")
    print(f"quad (scipy) {quad_result} {quad_error}")

    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    # Створення діапазону значень для x
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    # Створення графіка
    fig, ax = plt.subplots()

    # Малювання функції
    ax.plot(x, y, 'r', linewidth=2)

    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3)

    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')

    # Додавання меж інтегрування та назви графіка
    ax.axvline(x=a, color='gray', linestyle='--')
    ax.axvline(x=b, color='gray', linestyle='--')
    ax.set_title('Графік інтегрування f(x) = x^2 від ' + str(a) + ' до ' + str(b))
    plt.grid()
    plt.show()


if __name__ == "__main__":
    main()
