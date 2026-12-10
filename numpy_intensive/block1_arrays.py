import numpy as np

a = np.arange(24).reshape(2, 3, 4)

def find_index(p, arr: np.ndarray):
    i = p//(arr.shape[1] * arr.shape[2])
    i_remainder = p%(arr.shape[1] * arr.shape[2])
    j = i_remainder//arr.shape[2]
    j_remainder = i_remainder%arr.shape[2]
    k = j_remainder
    return (i, j, k)

for item in a.flat:
    f = find_index(item, a)
    assert item == a[f]


def test_exercise_1():
    assert a.sum(axis=0)[2, 3] == 34
    assert a.sum(axis=0).shape == (3, 4)
    assert a.sum(axis=1)[1, 0] == 48
    assert a.sum(axis=1).shape == (2, 4)
    assert a.sum(axis=2, keepdims=True)[0, 0, 0] == 6
    assert a.sum(axis=2, keepdims=True).shape == (2, 3, 1)
    assert a.reshape(4, -1).shape == (4, 6)
    assert np.array_equal(a[1, 2], [20, 21, 22, 23])
    assert a[1, 2].shape == (4,)
    try:
        a.reshape(5, -1)
    except ValueError:
        pass
    else:
        raise AssertionError("Must be ValueError")

test_exercise_1()

b = np.arange(12).reshape(3, 4)

def sum_all(x: np.ndarray):
    result = 0
    for i in range(0, x.shape[0]):
        for j in range(0, x.shape[1]):
            result += x[i, j]
    return result

def my_sum_v0(x, axis, keepdims=False): # bug
    result = []
    if axis == 0:
        for j in range(0, x.shape[1]):
            s = 0
            for i in range(0, x.shape[0]):
                s += x[i, j]
            result.append(s)
        if keepdims == True:
            result = [result]
    elif axis == 1:
        for i in range(0, x.shape[0]):
            s = 0 
            for j in range(0, x.shape[1]):
                s += x[i, j]
            if keepdims == False:
                result.append(s)
            else:
                result.append([s])
    else:
        raise ValueError("Axis can be only 0 or 1")
    return np.array(result)

def my_sum(x, axis, keepdims=False):
    result = []
    if axis == 0:
        for j in range(0, x.shape[1]):
            s = 0
            for i in range(0, x.shape[0]):
                s += x[i, j]
            result.append(s)
    elif axis == 1:
        for i in range(0, x.shape[0]):
            s = 0 
            for j in range(0, x.shape[1]):
                s += x[i, j]
            result.append(s)
    else:
        raise ValueError("Axis can be only 0 or 1")

    out_shape = list(x.shape)
    out_shape[axis] = 1
    if keepdims == True:
        result = np.array(result).reshape(out_shape)
    else:
        result = np.array(result)
    return result

z = np.zeros((0, 4), dtype=int)

assert np.array_equal(my_sum(b, 0), np.sum(b, 0))
assert np.array_equal(my_sum(b, 1), np.sum(b, 1))
assert np.array_equal(my_sum(b, 0, keepdims=True), np.sum(b, 0, keepdims=True))
assert np.array_equal(my_sum(b, 1, keepdims=True), np.sum(b, 1, keepdims=True))
assert np.array_equal(my_sum(z, 0), np.sum(z, 0))
assert np.array_equal(my_sum(z, 1), np.sum(z, 1))
assert np.array_equal(my_sum(z, 0, keepdims=True), np.sum(z, 0, keepdims=True))
assert np.array_equal(my_sum(z, 1, keepdims=True), np.sum(z, 1, keepdims=True))


### Exercise 3
def my_mean(a, axis, keepdims=False):
    i_max = a.shape[0]
    j_max = a.shape[1]
    k_max = a.shape[2]
    result = []
    out_shape = list(a.shape)
    out_shape[axis] = 1

    if axis == 0:
        for j in range(j_max):
            first_level_value = []
            for k in range(k_max):
                second_level_value = 0
                for i in range(i_max):
                    second_level_value += a[i, j, k]
                first_level_value.append(second_level_value/i_max)
            result.append(first_level_value)
         
    if axis == 1:
        for i in range(i_max):
            first_level_value = []
            for k in range(k_max):
                second_level_value = 0
                for j in range(j_max):
                    second_level_value += a[i, j, k]
                first_level_value.append(second_level_value/j_max)
            result.append(first_level_value)
    
    if axis == 2:
        for i in range(i_max):
            first_level_value = []
            for j in range(j_max):
                second_level_value = 0
                for k in range(k_max):
                    second_level_value += a[i, j, k]
                first_level_value.append(second_level_value/k_max)
            result.append(first_level_value)

    if keepdims == False:
        return np.array(result)
    else:
        return np.array(result).reshape(out_shape)
# Tests for my_mean()
x = np.arange(24).reshape(2, 3, 4)
x_edge = np.arange(8).reshape(2, 1, 4)    
assert np.array_equal(my_mean(x, 0), x.mean(0))
assert np.array_equal(my_mean(x, 1), x.mean(1))
assert np.array_equal(my_mean(x, 2), x.mean(2))
assert np.array_equal(my_mean(x, 0, keepdims=True), x.mean(0, keepdims=True))
assert np.array_equal(my_mean(x, 1, keepdims=True), x.mean(1, keepdims=True))
assert np.array_equal(my_mean(x, 2, keepdims=True), x.mean(2, keepdims=True))
assert np.array_equal(my_mean(x_edge, 0), x_edge.mean(0))
assert np.array_equal(my_mean(x_edge, 1), x_edge.mean(1))
assert np.array_equal(my_mean(x_edge, 2), x_edge.mean(2))
assert np.array_equal(my_mean(x_edge, 0, keepdims=True), x_edge.mean(0, keepdims=True))
assert np.array_equal(my_mean(x_edge, 1, keepdims=True), x_edge.mean(1, keepdims=True))
assert np.array_equal(my_mean(x_edge, 2, keepdims=True), x_edge.mean(2, keepdims=True))


# Exercise 3 (a)
ex_3_1 = np.mean(x, 1)
ex_3_1_loop = my_mean(x, 1)
assert np.array_equal(ex_3_1, ex_3_1_loop)
assert np.allclose(ex_3_1, ex_3_1_loop)
#print(ex_3_1)
#print(ex_3_1_loop)
#print(np.allclose(ex_3_1, ex_3_1_loop))

# Exercise 3(б)
def ex_3b(a):
    return np.sum(a**2, axis=2)

def ex_3b_loop(a):
    result = []
    for i in range(a.shape[0]):
        acc_first_level = []
        for j in range(a.shape[1]):
            sum_of_squares = 0
            for k in range(a.shape[2]):
                sum_of_squares += a[i, j, k]**2
            acc_first_level.append(sum_of_squares)
        result.append(acc_first_level)
    return(np.array(result))
assert np.allclose(ex_3b_loop(x), ex_3b(x))
assert np.allclose(ex_3b(x_edge), ex_3b_loop(x_edge))
assert ex_3b_loop(x).shape == ex_3b(x).shape

# Exercise 3(c)
def ex_3c(a):
    return np.max(a, axis=1)

def ex_3c_loop(a):
    result = []
    for i in range(a.shape[0]):
        acc_first_level = []
        for k in range(a.shape[2]):
            max_value = a[i, 0, k]
            for j in range(a.shape[1]):
                if a[i, j, k] > max_value:
                    max_value = a[i, j, k]
            acc_first_level.append(max_value)
        result.append(acc_first_level)
    return np.array(result)

assert ex_3c(x).shape == (2, 4)
assert ex_3c_loop(x).shape == (2, 4)
assert np.allclose(ex_3c(x), ex_3c_loop(x))
assert np.array_equal(ex_3c(x), ex_3c_loop(x))
assert ex_3c(x_edge).shape == (2, 4)
assert ex_3c_loop(x_edge).shape == (2, 4)
assert np.allclose(ex_3c(x_edge), ex_3c_loop(x_edge))
assert np.array_equal(ex_3c(x_edge), ex_3c_loop(x_edge))
assert np.allclose(ex_3c(-x), ex_3c_loop(-x))
assert np.array_equal(ex_3c(-x), ex_3c_loop(-x)) 
M = np.arange(6).reshape(2, 3)
def transp(a):
    result = []
    for i in range(a.shape[1]):
        row = []
        for j in range(a.shape[0]):
            row.append(a[j, i])
        result.append(row)
    return result
print(np.array(transp(M)))
