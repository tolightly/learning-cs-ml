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
a = np.arange(4)
b = 10 * np.arange(1, 4)
c = a - b
print(c)