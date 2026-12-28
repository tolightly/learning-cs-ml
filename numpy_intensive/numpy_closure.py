import numpy as np
import math

## Given
rng = np.random.default_rng(0)
E = rng.standard_normal((6, 4))
v = rng.standard_normal(4)

## Manual fuctions for testing
def normal(vec):
    sum_of_squares = 0
    for i in vec:
        sum_of_squares += i**2
    return math.sqrt(sum_of_squares)
assert normal([3, 4, 12]) == 13


def e_normalize_test(a):
    result = []
    for i in range(a.shape[0]):
        normalized_value = a[i]/normal(a[i])
        result.append(normalized_value)
    return np.array(result)
assert np.allclose(e_normalize_test(np.array([[1, 2, 3], [4, 5, 6]])), 
                   [[0.267261, 0.534522, 0.801784], [0.455842, 0.569803, 0.683763]])
