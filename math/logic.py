def implication(s1: bool, s2: bool) -> bool:
    if s1 and not s2:
        return False
    else:
        return True
def biconditional(s1: bool, s2: bool) -> bool:
    if (s1 and s2) or (not s1 and not s2):
        return True
    else:
        return False
#def land(s1: bool, s2: bool) -> bool:
    if s1 == True and s2 == True:
        return True
    else:
        return False
#def lor(s1: bool, s2: bool) -> bool:
    if s1 == True or s2 == True:
        return True
    else: 
        return False
def valid(premises, conclusion):
    if all(premises) and not conclusion:
        print("Premises: ", premises, "conclusion: ", conclusion)


valid([implication(True, True), True], True)

def first_table():
    p = [True, False]
    q = [True, False]
    r = [True, False]
    for p_value in p:
        for q_value in q:
            for r_value in r:
                print("p: ", p_value, "q: ", q_value, "r: ", r_value, "result: ", p_value or implication(q_value, r_value)) 

def second_table():
    p = [True, False]
    q = [True, False]
    for p_value in p:
        for q_value in q:
            print("p: ", p_value, "q: ", q_value, "implication: ", implication(p_value, q_value), "result: ", not implication(p_value, q_value)) 

def third_table():
    p = [True, False]
    q = [True, False]
    for p_value in p:
        for q_value in q:
            print("p: ", p_value, "q: ", q_value, "not p: ", not p_value, "result: ", (p_value and not p_value) or q_value) 


def inference_1():
    p = [True, False]
    q = [True, False]
    for p_value in p:
        for q_value in q:
            # Find contexample
            if implication(p_value, q_value) == True and q_value == True and p_value == False:
                print("Implication: ", implication(p_value, q_value), "q: ", q_value, "p: ", p_value)

def inference_2():
    p = [True, False]
    q = [True, False]
    for p_value in p:
        for q_value in q:
            # Find contexample
            if implication(p_value, q_value) == True and q_value == False and p_value == True:
                print("Implication: ", implication(p_value, q_value), "q: ", q_value, "p: ", p_value)
                
def inference_3():
    p = [True, False]
    q = [True, False]
    for p_value in p:
        for q_value in q:
            # Find contexample
            if (p_value or q_value) == True and p_value == True and q_value == True:
                print("p or q: ", (p_value or q_value), "q: ", q_value, "p: ", p_value)

#first_table()
#second_table()
#third_table()
#inference_1()
#inference_2()
#inference_3()

assert implication(True, True) == True
assert implication(True, False) == False
assert implication(False, True) == True
assert implication(False, False) == True
assert biconditional(True, True) == True
assert biconditional(True, False) == False
assert biconditional(False, True) == False
assert biconditional(False, False) == True

