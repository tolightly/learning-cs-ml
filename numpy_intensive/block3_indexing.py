import numpy as np
# Exercise D1
## (a)
P = np.arange(12).reshape(3, 4)
s_a = [2, 0, 2]
t_a = [1, 3, 1]
assert np.allclose(P[s_a, t_a], [9, 3, 9])
## (b)
s_b = np.array([0, 2])
t_b = [1, 2, 3]
s_b_upd = s_b[:, np.newaxis]
assert np.allclose(P[s_b_upd, t_b], [[1, 2, 3], [9, 10, 11]])
s_b_2 = [0, 2]
assert np.allclose(P[np.ix_(s_b_2, t_b)], [[1, 2, 3], [9, 10, 11]])
## edge case
e = np.array([], dtype=int)
e_2 = []
assert np.allclose(P[e], np.array([]).reshape(0, 4))
assert np.allclose(P[e_2], np.array([]).reshape(0, 4))
assert np.allclose(P[e, e], [])

# Exercise D2
## (a)
X = np.arange(-6, 6).reshape(3, 4)
result = X[X>0]
assert np.allclose(result, [1, 2, 3, 4, 5])
## (b)
row_sum = np.sum(X, axis=1)
result_row_sum = X[row_sum>0]
assert np.allclose(result_row_sum, [[2, 3, 4, 5]])
## (c)
X_sel = X[:, 1:3]
mask = X_sel < 0
X_sel[mask] = 0
assert np.allclose(X, [[-6, 0, 0, -3], [-2, 0, 0, 1], [2, 3, 4, 5]])
## (edge)
X_edge = np.arange(-15, -3).reshape(3, 4)
result_edge = X_edge[X_edge > 0]
row_sum_edge = np.sum(X_edge, axis=1)
result_row_sum_edge = X_edge[row_sum_edge > 0]
assert np.allclose(result_edge, [])
assert np.allclose(result_row_sum_edge, np.array([]).reshape(0, 4))
X_edge_sel = X_edge[:, 1:3]
mask = X_edge_sel < 0
X_edge_sel[mask] = 0
assert np.allclose(X_edge, [[-15, 0, 0, -12], [-11, 0, 0, -8], [-7, 0, 0, -4]])
# Exercise D6
x = np.arange(10)
X = np.arange(12).reshape(3, 4)
assert np.allclose(x[::-1], [9, 8, 7, 6, 5, 4, 3, 2, 1, 0])
assert np.allclose(x[-3:], [7, 8, 9])
assert np.allclose(x[:2:-2], [9, 7, 5, 3])
assert np.allclose(x[7:-8:-2], [7, 5, 3])
assert np.allclose(X[::-1, 1], [9, 5, 1])
assert X[1:, ::2].shape == (2, 2)
assert np.allclose(x[10:], []) 
assert np.allclose(x[-20:3], [0, 1, 2])
y = np.arange(8) 
Y = np.arange(20).reshape(4, 5)
assert np.allclose(y[6:1:-2], [6, 4, 2])
assert np.allclose(y[-2::-3], [6, 3, 0])
assert np.allclose(Y[::2, ::-1], [[4, 3, 2, 1, 0], [14, 13, 12, 11, 10]])
assert np.allclose(Y[::2][::-1], [[10, 11, 12, 13, 14], [0, 1, 2, 3, 4]])

# Exercise D3
Q = np.random.default_rng(1).integers(0, 100, (3, 5))
## a
sort_indices = np.argsort(Q, axis=1)
assert sort_indices.shape == (3, 5)
assert np.allclose(sort_indices, [[4, 0, 1, 2, 3], [0, 3, 4, 1, 2], [4, 2, 1, 3, 0]])
## b
rows = np.arange(Q.shape[0])[:, np.newaxis]
assert rows.shape == (3, 1)
sorted_Q = Q[rows, sort_indices]
assert np.allclose(sorted_Q, np.sort(Q, 1))
## Edge 
Q_edge = np.random.default_rng(1).integers(0, 100, (3, 1))
sort_indices_edge = np.argsort(Q_edge, axis=1)
assert sort_indices_edge.shape == (3, 1)
assert np.allclose(sort_indices_edge, [[0], [0], [0]])
rows_edge = np.arange(Q_edge.shape[0])[:, np.newaxis]
assert rows_edge.shape == (3, 1)
sorted_Q_edge = Q_edge[rows_edge, sort_indices_edge]
assert np.allclose(sorted_Q_edge, np.sort(Q_edge, 1))

# Exercise D7
## a
v = np.zeros(5) # [0, 0, 0, 0, 0]
idx = [0, 1, 0, 3, 0]
v[idx] += 1
assert np.allclose(v, [1, 1, 0, 1, 0]) # [1, 1, 0, 1, 0]
## b
w = np.zeros(5)
np.add.at(w, idx, 1)
assert np.allclose(w, [3, 1, 0, 1, 0])
## Edge
v_edge = np.zeros(5)
idx_edge = []
v_edge[idx_edge] += 1
assert np.allclose(v_edge, np.zeros(5))
np.add.at(v_edge, idx_edge, 1)
assert np.allclose(v_edge, np.zeros(5))

# Exercise D8
Q = np.random.default_rng(1).integers(0, 100, (3, 5))
## a
mask = Q < 50
assert mask.shape == (3, 5)
row_mask = np.any(mask, axis=1)
assert row_mask.shape == (3,)
assert np.allclose(row_mask, [True, True, True])
d8_a = Q[row_mask, :]
assert d8_a.shape == (3, 5)
assert np.allclose(d8_a, Q)
## b
mask_b = Q >= 50
assert mask_b.shape == (3, 5)
column_mask_b = np.all(mask_b, axis=0)
assert column_mask_b.shape == (5,)
assert np.allclose(column_mask_b, [False, False, False, False, False])
d8_b = Q[:, column_mask_b]
assert d8_b.shape == (3, 0)
assert np.allclose(d8_b, [])
## Edge case
Q_edge = np.random.default_rng(1).integers(0, 100, (1, 5)) # [[47 51 75 95  3]]
mask_a_edge = Q_edge < 50
mask_b_edge = Q_edge >= 50
row_mask_edge = np.any(mask_a_edge, axis=1)
assert row_mask_edge.shape == (1,)
assert np.allclose(row_mask_edge, [True])
column_mask_edge = np.all(mask_b_edge, axis=0)
assert column_mask_edge.shape == (5,)
assert np.allclose(column_mask_edge, [False, True, True, True, False])
d8_edge_a = Q_edge[row_mask_edge, :]
d8_edge_b = Q_edge[:, column_mask_edge]
assert d8_edge_a.shape == (1, 5)
assert d8_edge_b.shape == (1, 3)
assert np.allclose(d8_edge_a, Q_edge)
assert np.allclose(d8_edge_b, [51, 75, 95])

# Exercise D4
a = np.arange(12).reshape(3, 4).copy()
a[0, 0] = 100
assert a[1].base is a
assert a[:, ::2].base is a
assert a[[0, 2]].base is not a
assert a[a > 5].base is not a
assert a.T.base is a

# Exercise D5
z = np.zeros((5, 6, 7))
assert z[:, [0, 1], [2, 3]].shape == (5, 2) 
assert z[[0, 1], :, [2, 3]].shape == (2, 6)
assert z[1:3, [0, 2, 4]].shape == (2, 3, 7)
assert z[::2][::2].shape == (2, 6, 7)
assert z[1:][:, ::3].shape == (4, 2, 7)
z4 = np.zeros((4, 5, 6, 7))
assert z4[:, [0, 1], :, [2, 3]].shape == (2, 4, 6)
assert z[1].shape == (6, 7)
assert z[1][::2].shape == (3, 7)
assert z[::2].shape == (3, 6, 7)
assert z[::2][1].shape == (6, 7)
assert z[:, 0].shape == (5, 7)
assert z[:, 0][:, ::3].shape == (5, 3)

# Question T1
X = np.arange(-6, 6).reshape(3, 4)
X[X[:, 0] > 0][:, 1] = 100
assert np.allclose(X, np.arange(-6, 6).reshape(3, 4))
assert X[X[:, 0] > 0][:, 1].base is not X

X = np.arange(-6, 6).reshape(3, 4)
X[:, 1][X[:, 0] > 0] = 100
assert np.allclose(X, [[-6, -5, -4, -3], [-2, -1, 0, 1], [2, 100, 4, 5]])
assert X[:, 1][X[:, 0] > 0].base is not X

assert np.shares_memory(x, x[[0, 2, 4]]) == False

# Close exercise
X = np.array([[ 3, -1,  4],
              [-2,  5,  0],
              [ 1, -6,  2],
              [ 7,  8, -9]])
assert X.shape == (4, 3)
y = np.array([1, 1, 2, 2])
assert y.shape == (4, )
## 1
rows = np.arange(X.shape[0])
assert rows.shape == (4,)
assert np.allclose(rows, [0, 1, 2, 3])
result_1 = X[rows, y]
assert result_1.shape == (4, )
assert np.allclose(result_1, [-1, 5, 2, -9])
## 2
mask = result_1 > 0
assert mask.shape == (4,)
assert np.allclose(mask, [False, True, True, False])
result_2 = X[mask, :]
assert result_2.shape == (2, 3)
assert np.allclose(result_2, [[-2,  5,  0], [ 1, -6,  2]])
## 3
assert result_1.base is not X
assert np.shares_memory(result_1, X) == False
assert result_2.base is not X
assert np.shares_memory(result_2, X) == False
assert X[:, :2].base is X
assert np.shares_memory(X[:, :2], X) == True
## edge case
y_edge = np.array([1, 0, 1, 2])
result_1_edge = X[rows, y_edge]
assert result_1_edge.shape == (4, )
assert np.allclose(result_1_edge, [-1, -2, -6, -9])
mask_edge = result_1_edge > 0
assert mask_edge.shape == (4,)
assert np.allclose(mask_edge, [False, False, False, False])
result_2_edge = X[mask_edge, :]
assert result_2_edge.shape == (0, 3)
assert np.allclose(result_2_edge, np.zeros((0, 3)))