def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    res = []
    for arr in a:
        temp = 0
        if len(arr) != len(b): return -1
        for i in range(len(arr)):
            temp += arr[i] * b[i]
        res.append(temp)
    return res