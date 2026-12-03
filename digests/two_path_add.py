"""Toy model of two-path addition, inspired by Anthropic's
"Tracing the Thoughts of a Large Language Model" (2025).

The article reports that Claude adds two numbers using two parallel
paths: one estimates the approximate sum, the other computes the exact
last digit. This file is my own toy version of that idea, not the
model's actual mechanism.
"""

def two_path_add (a, b):
    """Add two non-negative integers by floor-to-10 estimate, last digit and carry.

    The rough path rounds both numbers down to tens, so the true sum lies
    in a 20-number window that contains two candidates with the right
    last digit. A carry flag picks between them.

    Raises:
        TypeError: if a or b is not a non-negative integer.
    """
    if not isinstance(a, int) or not isinstance(b, int) or ((a < 0) or (b < 0)):
         raise TypeError("Arguments have to be non-negative integers")
      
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
             return item
        elif (ld[0] == last_digit_helper(str(item))) and i == 0:
            i = 1
            continue
        else:
             continue

def two_path_add_2(a, b):
    """Same as two_path_add, with the last digit computed by modulo.

    Raises:
        TypeError: if a or b is not a non-negative integer.
    """
    if not isinstance(a, int) or not isinstance(b, int) or ((a < 0) or (b < 0)):
        raise TypeError("Arguments have to be non-negative integers")   
    a_round_floor = a//10*10
    b_round_floor = b//10*10
    ar = range(a_round_floor + b_round_floor, a_round_floor + b_round_floor + 20)
    overflow = False
    last_digit = (a % 10 + b % 10) % 10
    if (a % 10 + b % 10) > 9:
         overflow = True

    for item in ar:
        if last_digit == item % 10 and overflow == False:
            return item
        elif last_digit == item % 10 and overflow == True:
             overflow = False
             continue
        else:
             continue

def two_path_add_3 (a, b):
    """Add two non-negative integers by floor-to-5 estimate and last digit, no carry.

    Rounding each number down to a multiple of 5 errs by 0..4, so
    a + b lies in [S, S + 8], where S is the sum of the rounded values.
    These 9 consecutive numbers hold each last digit at most once,
    so the last digit alone picks the answer.

    Raises:
        TypeError: if a or b is not a non-negative integer.
    """
    if not isinstance(a, int) or not isinstance(b, int) or ((a < 0) or (b < 0)):
         raise TypeError("Arguments have to be non-negative integers")

    a_round_floor_5 = a//5*5
    b_round_floor_5 = b//5*5
    ar = range(a_round_floor_5 + b_round_floor_5, a_round_floor_5 + b_round_floor_5 + 9)
    last_digit = (a % 10 + b % 10) % 10

    for item in ar:
        if last_digit == item % 10:
             return item


# Tests
a = range(0, 100)
def check_all_in_range(r):
     i = 0
     i_max = len(r)
     while i < i_max:
          j = 0
          while j < i_max:
               assert two_path_add(r[i], r[j]) == r[i] + r[j]
               assert two_path_add_2(r[i], r[j]) == r[i] + r[j]
               assert two_path_add_3(r[i], r[j]) == r[i] + r[j]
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

check_all_in_range(a)