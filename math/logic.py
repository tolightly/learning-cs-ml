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

assert implication(True, True) == True
assert implication(True, False) == False
assert implication(False, True) == True
assert implication(False, False) == True
assert biconditional(True, True) == True
assert biconditional(True, False) == False
assert biconditional(False, True) == False
assert biconditional(False, False) == True