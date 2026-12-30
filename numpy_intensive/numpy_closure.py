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
def E_norm_test(a):
    result = []
    for i in range(a.shape[0]):
        if math.isclose(normal(a[i]), 0):
            normalized_value = a[i]*0
        else: 
            normalized_value = normalized_vector(a[i])
        result.append(normalized_value)
    return np.array(result)
assert np.allclose(E_norm_test(np.array([[1, 2, 3], [4, 5, 6]])), 
                   [[0.267261, 0.534522, 0.801784], [0.455842, 0.569803, 0.683763]])
assert np.allclose(E_norm_test(np.array([[0, 0, 0], [4, 5, 6]])), 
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
assert neighbors_test(np.array([[2, 1]])).shape == (1, 0) # edge case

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
E_edge_case_1 = rng.standard_normal((6, 4))[0:1, :]


## numpy_closure realization
### E_norm
def E_norm_alternative(a):
    return np.apply_along_axis(normalized_vector, axis=1, arr=a)
assert np.allclose(E_norm_alternative(E), E_norm_test(E))
#assert np.allclose(E_norm(E_edge_case_0), E_norm_test(E_edge_case_0), equal_nan=True)

def E_norm(a):
    a_squares = a**2
    assert a_squares.shape == (6, 4)
    sum_of_squares = np.sum(a_squares, axis=1)
    assert sum_of_squares.shape == (6,)
    normal_arr = np.sqrt(sum_of_squares)
    assert normal_arr.shape == (6,)
    result = a/normal_arr[:, np.newaxis]
    result[np.isnan(result)] = 0
    return result
assert np.allclose(E_norm(E), E_norm_test(E))
assert np.allclose(E_norm(E), E_norm_alternative(E))
assert np.allclose(E_norm(E_edge_case_0), E_norm_test(E_edge_case_0))

### S
def S(arr):
    a = arr[:, :, np.newaxis]
    b = arr.T
    product_S = a*b
    dot_product_S = np.sum(product_S, axis=1)
    a_sum_of_square = np.sum(arr**2, axis=1)
    a_normal = np.sqrt(a_sum_of_square)
    b_sum_of_square = np.sum(b**2, axis=0)
    b_normal = np.sqrt(b_sum_of_square)
    normal_product = a_normal[:, np.newaxis]*b_normal
    cos_sim = dot_product_S/normal_product
    return cos_sim
assert np.allclose(S(E), create_S_test(E))
def S_test_on_E():
    a = E[:, :, np.newaxis]
    assert a.shape == (6, 4, 1)
    b = E.T
    assert b.shape == (4, 6)
    product_S = a*b
    assert product_S.shape == (6, 4, 6)
    dot_product_S = np.sum(product_S, axis=1)
    assert dot_product_S.shape == (6, 6)
    a_sum_of_square = np.sum(E**2, axis=1)
    assert a_sum_of_square.shape == (6,)
    a_normal = np.sqrt(a_sum_of_square)
    assert a_normal.shape == (6,)
    b_sum_of_square = np.sum(b**2, axis=0)
    assert b_sum_of_square.shape == (6,)
    b_normal = np.sqrt(b_sum_of_square)
    assert b_normal.shape == (6,)
    normal_product = a_normal[:, np.newaxis]*b_normal
    assert normal_product.shape == (6, 6)
    cos_sim = dot_product_S/normal_product
    assert cos_sim.shape == (6, 6)
    return cos_sim
S_test_on_E()


def S_simple(arr):
    normals_vectors = np.sqrt(np.sum(arr**2, axis=1))
    normalized_vectors_arr = arr/normals_vectors[:, np.newaxis]
    result = np.sum(normalized_vectors_arr[:, :, np.newaxis] * normalized_vectors_arr.T, axis=1)
    return result
assert np.allclose(S(E), S_simple(E))


### Neighbors
def neighbors(a):
    if a.ndim == 2 and a.shape[0] == 1:
        return np.array([[]])
    similarity_array = S(a)
    mask = np.arange(a.shape[0]) == np.arange(a.shape[0])[:, np.newaxis]
    similarity_array[mask] = -2
    argsort = np.argsort(similarity_array, axis=1, descending=True)
    return argsort[:, 0:2]
assert np.allclose(neighbors(E), neighbors_test(E))
assert neighbors(E_edge_case_1).shape == (1, 0)
assert np.allclose(neighbors(np.array([[1., 0], [2, 0], [0, 1], [1, 1]])), [[1, 3], [0, 3], [3, 0], [0, 1]])

### Projection
def proj(a, v):
    product = a*v
    dot_product_proj = np.sum(product, axis=1)
    v_sum_of_square = np.sum(v**2)
    v_normal = np.sqrt(v_sum_of_square)
    return dot_product_proj/v_normal
assert np.allclose(proj(E, v), proj_test(E, v))
def test_proj():
    product = E*v
    assert product.shape == (6, 4)
    dot_product_proj = np.sum(product, axis=1)
    assert dot_product_proj.shape == (6,)
    v_sum_of_square = np.sum(v**2)
    assert v_sum_of_square.shape == ()
    v_normal = np.sqrt(v_sum_of_square)
    assert v_normal.shape == ()
    return dot_product_proj/v_normal  
test_proj()

def positive(a, v):
    projection_arr = proj(a, v)
    return projection_arr[projection_arr > 0]
assert np.allclose(positive(E, v), proj_test_positive(E, v))
