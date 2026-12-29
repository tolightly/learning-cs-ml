import numpy as np
import math

## Given
rng = np.random.default_rng(0)
E = rng.standard_normal((6, 4))
v = rng.standard_normal(4)

## Helper math functions
def normal(vec):
    sum_of_squares = 0
    for i in vec:
        sum_of_squares += i**2
    return math.sqrt(sum_of_squares)
assert normal([3, 4, 12]) == 13

def normalized_vector(v):
    return v/normal(v)

def dot_product(a, b):
    return np.sum(a*b)
assert dot_product(np.array([2, 3, 4]), np.array([5, 6, 7])) == 56

def cos_similarity(a, b):
    return dot_product(a, b)/(normal(a) * normal(b))
assert math.isclose(cos_similarity(np.array([2, 1]), np.array([4, 2])), 1)

def projection(a, b):
    return dot_product(a, b)/normal(b)
assert projection(np.array([3, 4]), np.array([10, 0])) == 3

## Manual fuctions for testing
def e_normalize_test(a):
    result = []
    for i in range(a.shape[0]):
        if math.isclose(normal(a[i]), 0):
            normalized_value = a[i]*0
        else: 
            normalized_value = normalized_vector(a[i])
        result.append(normalized_value)
    return np.array(result)
assert np.allclose(e_normalize_test(np.array([[1, 2, 3], [4, 5, 6]])), 
                   [[0.267261, 0.534522, 0.801784], [0.455842, 0.569803, 0.683763]])
assert np.allclose(e_normalize_test(np.array([[0, 0, 0], [4, 5, 6]])), 
                   [[0, 0, 0], [0.455842, 0.569803, 0.683763]]) # edge case

def create_S_test(a):
    result = []
    for i in range(a.shape[0]):
        row = []
        for j in range(a.shape[0]):
            value = cos_similarity(a[i], a[j])
            row.append(value)
        result.append(row)
    return np.array(result)
assert np.allclose(create_S_test(np.array([[2, 1],[-2, -1]])), np.array([[1, -1], [-1, 1]]))

def neighbors_test(a):
    result = []
    for i in range(a.shape[0]):
        raw_row = []
        for j in range(a.shape[0]):
                value = (cos_similarity(a[i], a[j]), j)
                if i != j:
                    raw_row.append(value)
        list.sort(raw_row, reverse=True)
        row = []
        for item in raw_row:
            row.append(item[1])
        result.append(row[0:2])
    return np.array(result)
assert np.allclose(neighbors_test(np.array([[2, 1], [-1, -2], [3, 4], [4, 3]])), 
                   np.array([[3, 2], [0, 3], [3, 0], [0, 2]]))
assert np.allclose(neighbors_test(np.array([[2, 1]])), []) # edge case

def proj_test(a, v):
    result = []
    for i in range(a.shape[0]):
        result.append(projection(a[i], v))
    return np.array(result)
assert np.allclose(proj_test(np.array([[4, 5], [-2, 10]]), np.array([1, 0])), np.array([4, -2]))

def proj_test_positive(a, v):
    result = []
    for i in range(a.shape[0]):
        projection_value = projection(a[i], v)
        if projection_value > 0:
            result.append(projection_value)
    return np.array(result)
assert np.allclose(proj_test_positive(np.array([[4, 5], [-2, 10]]), np.array([1, 0])), np.array([4]))

## edge cases
E_edge_case_0 = rng.standard_normal((6, 4))
E_edge_case_0[0, :] = [0, 0, 0, 0]
E_edge_case_1 = rng.standard_normal((6, 4))[0, :]

## numpy_closure realization
def E_norm(a):
    return np.apply_along_axis(normalized_vector, axis=1, arr=a)
assert np.allclose(E_norm(E), e_normalize_test(E))

print(E)
print(E[:, np.newaxis])
def S():
    E_upd_1 = E[:,:, np.newaxis]
    E_upd_2 = E.T[np.newaxis, :, :]

    return np.apply_along_axis(cos_similarity(E_upd_1, E_upd_2), axis=1)
    
print(S())