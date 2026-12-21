import numpy as np

x = np.arange(10) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(x[2:8]) # [2, 3, 4, 5, 6, 7]
# print(x[2:8:-1]) # []
# print(x[2:8:2]) # [2, 4, 6]
# print(x[8:2]) # []
# print(x[8:2:-1]) # [8 7 6 5 4 3]
# print(x[2:2]) # []
# print(x[-6:-2])
# print(x[-3:3:-1])
# print(x[3:])
# print(x[3::-1])
x_3 = np.arange(24).reshape(2, 3, 4)
#print(x[3].shape)
#print(x[3:4].shape)
#print(x_3[0].shape)
#print(x_3[0:1])
#print(x_3[0:1,0:1])
#print(x_3[0:1, 0:1, 0:1])
#print(x_3[:, 0:1].shape)
#print(x_3[:, :, 0:1].shape)
#print(x_3[:, 0:2])
#print(x_3[:, :, 0:2])
#print(x_3[0:2, 0:2, 0:2])
x_4 = np.arange(120).reshape(2, 3, 4, 5)
a = np.arange(12).reshape(3, 4)
r = a.T.reshape(12)
r[0] = 100
print(r)
print(a)
print(r.base is None)