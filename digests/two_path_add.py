def two_path_add (a, b):
    if not isinstance(a, int) or not isinstance(b, int):
         raise TypeError("Arguments gave to be integers")

    
    a_round_floor = a//10*10
    b_round_floor = b//10*10
    ar = range(a_round_floor + b_round_floor, a_round_floor + b_round_floor + 20)
    def last_digit_helper(s: str):
                i_max = len(s)
                i = 0
                result = ""
                while i < i_max:
                    if i == (i_max - 1):
                        result = s[i]
                    i += 1
                return int(result)
    def last_digit():
        str_a = str(a)
        str_b = str(b)
        overflow = False
        sum = last_digit_helper(str_a) + last_digit_helper(str_b)
        if sum > 9:
            overflow = True
        return (last_digit_helper(str(sum)), overflow)
    ld = last_digit()
    i = 0
    if ld[1] == False:
        i = 1
    for item in ar:
        if (ld[0] == last_digit_helper(str(item))) and i == 1:
             assert item == a + b
             return item
        elif (ld[0] == last_digit_helper(str(item))) and i == 0:
            i = 1
            continue
        else:
             continue

# Test
def check_all_in_range(r):
     i = 0
     i_max = len(r)
     while i < i_max:
          j = i + 1
          while j < i_max:
               two_path_add(r[i], r[j])
               j += 1
          i += 1

try:
     two_path_add(2.5, 3)  
except TypeError:
     pass
else:
     raise AssertionError("Must be TypeError")
try:
     two_path_add("12", 3)  
except TypeError:
     pass
else:
     raise AssertionError("Must be TypeError")
a = range(10, 100)
check_all_in_range(a)
