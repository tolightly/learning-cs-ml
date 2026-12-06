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

# def my_sum(x, axis, keepdims=False): # bug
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

    axis_indices = list(x.shape)
    axis_indices[axis] = 1
    if keepdims == True:
        result = np.array(result).reshape(axis_indices)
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
