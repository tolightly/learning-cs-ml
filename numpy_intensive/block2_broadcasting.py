import numpy as np
### Exercise 1A
# (а) `(5,4)` і `(4,)`
# (5, 4) + (1, 4) -> (5, 4)
a_11 = np.zeros((5, 4))
a_12 = np.zeros((4, ))
assert (a_11 + a_12).shape == (5, 4)

# (б) `(5,4)` і `(5,)`
# (5, 4) + (1, 5) -> ValueError
a_21 = np.zeros((5, 4))
a_22 = np.zeros((5, ))
# print((a_21 + a_22).shape) 
#ValueError: operands could not be broadcast together with shapes (5,4) (5,) 

# (в) `(6,1,4)` і `(5,1)` 
# (6, 1, 4) + (1, 5, 1) -> (6, 5, 4)
a_31 = np.zeros((6, 1, 4))
a_32 = np.zeros((5, 1))
assert (a_31 + a_32).shape == (6, 5, 4)

# (г) `(1,)` і `(0,)`
# Prediction: (1,) + (0,) -> (1,) ?? З самого початку був невпевнений. Перевірка показала хибність. Далі наведений розбір.
# Повинно бути: (1,) + (0,) -> (0,)
a_41 = np.zeros((1,))
a_42 = np.zeros((0,))
assert (a_41 + a_42).shape == (0,)

# (д) `(3,)` і `(0,)` 
# (3,) + (0,) -> ValueError
a_51 = np.zeros((3,))
a_52 = np.zeros((0,))
#print((a_51 + a_52).shape) # -> ValueError: operands could not be broadcast together with shapes (3,) (0,) 

# (е) `()` і `(2,3)`
# Скаляр на масив -> (2, 3)
a_61 = np.array(3)
a_62 = np.zeros((2, 3))
assert (a_61 + a_62).shape == (2, 3)

# (є) `(2,1)` і `(8,4,3)`
# (1, 2, 1) + (8, 4, 3) -> ValueError
a_71 = np.zeros((2, 1))
a_72 = np.zeros((8, 4, 3))
#print((a_71 + a_72).shape) # -> ValueError: operands could not be broadcast together with shapes (2,1) (8,4,3)  

### Exercise A2
def ex_a2_loop_a(a1, a2):
    result = []
    for i in range(a1.shape[0]):
        row = []
        for j in range(a2.shape[0]):
            value = a1[i] - a2[j]
            row.append(value)
        result.append(row)
    return np.array(result)

def ex_a2_loop_b(a1, a2):
    result = []
    for j in range(a2.shape[0]):
        row = []
        for i in range(a1.shape[0]):
            value = a1[i] - a2[j]
            row.append(value)
        result.append(row)
    return np.array(result)

def ex_a2_loop_c():
    c = np.arange(5) # -> (5,)
    d = np.zeros((5, 4)) # -> (5, 4)
    result = []
    for i in range(d.shape[0]):
        row = []
        for j in range(d.shape[1]):
            value = d[i, j] + c[i]
            row.append(value)
        result.append(row)
    return np.array(result)

a = np.arange(4)
b = 10 * np.arange(1, 4)
T = a.reshape(4, 1) - b.reshape(1, 3)
R = a[np.newaxis, :] - b[: ,np.newaxis]
T_loop = ex_a2_loop_a(a, b)
R_loop = ex_a2_loop_b(a, b)

c = np.arange(5) # -> (5,)
d = np.zeros((5, 4)) # -> (5, 4)
Q = c[:, np.newaxis] + d

assert T.shape == (4, 3)
assert R.shape == (3, 4)
assert T_loop.shape == (4, 3)
assert R_loop.shape == (3, 4)
assert Q.shape == (5, 4)
assert ex_a2_loop_c().shape == (5, 4)
assert np.allclose(T, T_loop)
assert np.allclose(R, R_loop)
assert np.allclose(Q, ex_a2_loop_c())

### Exercise B1
X = np.arange(12.0).reshape(4, 3)
column_mean = np.mean(X, axis=0) # -> (3, )
answer_column = X - column_mean # -> (4, 3)
row_mean = np.mean(X, axis=1, keepdims=True) # -> (4, 1)
answer_row = X - row_mean
# Edge case
X_edge = np.arange(3.0).reshape(1, 3)
column_mean_edge = np.mean(X_edge, axis=0) # -> (3,)
answer_column_edge = X_edge - column_mean_edge # -> (1, 3)
row_mean_edge = np.mean(X_edge, axis=1, keepdims=True) # -> (1, 1)
answer_row_edge = X_edge - row_mean_edge # -> (1, 3) 
# Loop functions
def ex_b1_a(a):
    result = []
    means = np.mean(a, axis=0)
    for i in range(a.shape[0]):
        row = []
        for j in range(a.shape[1]):
            row.append(a[i, j] - means[j])
        result.append(row)
    return np.array(result)
def ex_b1_b(a):
    result = []
    means = np.mean(a, axis=1)
    for i in range(a.shape[0]):
        row = []
        for j in range(a.shape[1]):
            row.append(a[i, j] - means[i])
        result.append(row)
    return np.array(result)
# Tests
assert answer_column.shape == (4, 3)
assert column_mean.shape == (3,)
assert answer_row.shape == (4, 3)
assert row_mean.shape == (4, 1)
assert ex_b1_a(X).shape == (4, 3)
assert ex_b1_b(X).shape == (4, 3)
assert np.allclose(answer_column, ex_b1_a(X))
assert np.allclose(answer_row, ex_b1_b(X))
assert answer_column_edge.shape == (1, 3)
assert column_mean_edge.shape == (3,)
assert row_mean_edge.shape == (1, 1)
assert answer_row_edge.shape == (1, 3)
assert ex_b1_a(X_edge).shape == (1, 3)
assert ex_b1_b(X_edge).shape == (1, 3)
assert np.allclose(answer_column_edge, ex_b1_a(X_edge))
assert np.allclose(answer_row_edge, ex_b1_b(X_edge))

assert np.allclose(np.mean(answer_row, axis=1), 0)
assert np.allclose(np.mean(answer_column, axis=0), 0)
assert np.allclose(np.mean(answer_row_edge, axis=1), 0)
assert np.allclose(np.mean(answer_column_edge, axis=0), 0)

# Additional question - nuance
Y = np.arange(9.0).reshape(3, 3)
column_mean_y = np.mean(Y, axis=0)
answer_column_y = Y - column_mean_y
row_mean_y = np.mean(Y, axis=1, keepdims=True)
answer_row_y = Y - row_mean_y
assert answer_column_y.shape == (3, 3)
assert column_mean_y.shape == (3,)
assert answer_row_y.shape == (3, 3)
assert row_mean_y.shape == (3, 1)
assert ex_b1_a(Y).shape == (3, 3)
assert ex_b1_b(Y).shape == (3, 3)
assert np.allclose(answer_column_y, ex_b1_a(Y))
assert np.allclose(answer_row_y, ex_b1_b(Y))
assert np.allclose(np.mean(answer_row_y, axis=1), 0)
assert np.allclose(np.mean(answer_column_y, axis=0), 0)

### Exercise B2
## (a)
observation = np.array([183, 80]) # -> (2, )
codes = np.array([	[145, 50],
					[170, 83],
					[190, 103],
					[202, 130]]) # -> (4, 2)
diff = observation - codes
diff_square = diff**2
diff_sum = np.sum(diff_square, axis=-1)
distances = np.sqrt(diff_sum)
answer = np.argmin(distances)
print(answer)