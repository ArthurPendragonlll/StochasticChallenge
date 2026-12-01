"""Finite-capacity inventory losses and fleet allocation used in stages 3 and 5."""

import numpy as np
import pandas as pd


def matrix_exp(matrix):
    # Scale to norm <= 1, sum the Taylor series, then undo scaling by squaring.
    squares = max(0, int(np.ceil(np.log2(max(1., np.linalg.norm(matrix, np.inf))))))
    scaled = matrix / 2**squares
    term = result = np.eye(len(matrix))
    for k in range(1, 25):
        term = term @ scaled / k
        result = result + term
    for _ in range(squares):
        result = result @ result
    return result

def expected_losses(capacity, hourly_rates):
    # Rows correspond to starting stocks. Columns count failed pickups and returns.
    n_states = capacity + 1
    losses = np.zeros((n_states, 2))
    for hour, rates_at_hour in hourly_rates.iloc[::-1].iterrows():
        birth = rates_at_hour.lambda_returns
        death = rates_at_hour.mu_pickups
        block = np.zeros((n_states + 2, n_states + 2))
        j = np.arange(capacity)
        block[j, j+1] = birth
        block[j+1, j] = death
        block[np.arange(n_states), np.arange(n_states)] = -block[:n_states, :n_states].sum(axis=1)
        block[0, n_states] = death
        block[capacity, n_states+1] = birth
        # One-hour transition and integrated boundary rewards (augmented generator).
        step = matrix_exp(block)
        transition = step[:n_states, :n_states]
        assert np.allclose(transition.sum(axis=1), 1) and transition.min() >= -1e-10
        losses = step[:n_states, n_states:] + transition @ losses
    assert losses.min() >= -1e-10
    return losses


def allocate(losses, budget):
    # Minimum cost for each exact bike total after processing each station.
    best = np.full(budget + 1, np.inf)
    best[0] = 0
    choices = {}
    for station, station_costs in losses.items():
        alternatives = np.full((len(station_costs), budget + 1), np.inf)
        for stock, cost in enumerate(station_costs.sum(axis=1)):
            if stock <= budget:
                alternatives[stock, stock:] = best[:budget + 1 - stock] + cost
        choices[station] = alternatives.argmin(axis=0)
        best = alternatives.min(axis=0)

    remaining = budget
    result = {}
    for station in reversed(choices):
        result[station] = int(choices[station][remaining])
        remaining -= result[station]
    assert remaining == 0
    return pd.Series(result), best[budget]
