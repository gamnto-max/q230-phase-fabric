# Bloque P1
import math
import random

ANGLES_RAD = (0.0, math.pi / 6.0, math.pi / 3.0)


def pair_prob(theta_a: float, theta_b: float) -> float:
    return math.cos(theta_a - theta_b) ** 2


def sample_round(rng: random.Random, theta_a: float, theta_b: float):
    p_eq = pair_prob(theta_a, theta_b)
    a = 1 if rng.random() < 0.5 else 0
    same = rng.random() < p_eq
    b = a if same else (1 - a)
    return a, b
# Bloque P2
def run_gpt(n_rounds: int = 1000, seed: int = 42) -> dict:
    rng = random.Random(seed)
    eq_hits = 0
    sum_a = 0
    sum_b = 0
    for _ in range(n_rounds):
        ta = rng.choice(ANGLES_RAD)
        tb = rng.choice(ANGLES_RAD)
        a, b = sample_round(rng, ta, tb)
        eq_hits += int(a == b)
        sum_a += a
        sum_b += b
    return {
        "n_rounds": n_rounds,
        "seed": seed,
        "p_equal": eq_hits / n_rounds,
        "marg_a": sum_a / n_rounds,
        "marg_b": sum_b / n_rounds,
    }
