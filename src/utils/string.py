def rotate_string(s, n):
    if not s:
        return s

    n %= len(s)
    return s[n:] + s[:n]
