def first_bad(lo, hi, bad):

    # Base case
    if lo == hi:
        return lo, 0

    # Find middle
    mid = (lo + hi) // 2

    # If middle is faulty, search left side
    if mid >= bad:
        v, t = first_bad(lo, mid, bad)

    # If middle is good, search right side
    else:
        v, t = first_bad(mid + 1, hi, bad)

    # Count this test
    return v, t + 1


# Main program
version, tests = first_bad(1, 16, 11)

print("First faulty version:", version)
print("Number of tests:", tests)