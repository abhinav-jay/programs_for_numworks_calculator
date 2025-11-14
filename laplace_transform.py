import math


def laplace(f, s, t_max=None, dt=0.01):
    # define t_max
    if s > 0:
        t_max = 10.0 / s  # enough for most decaying functions
    else:
        t_max = 20.0  # fallback for slow decays

    total = 0.0
    t = 0.0
    while t < t_max:
        total += f(t) * math.exp(-s * t) * dt
        t += dt
    return total


def result(f, s):
    print(laplace(f, s))


# Example fonction:
f = lambda t: math.exp(-4 * t)  # e^(-4t)
