def lcs_length(x: str, y: str) -> int:
    return len(_hirschberg(x, y))


def _hirschberg(x: str, y: str):
    if len(x) == 0:
        return ""
    if len(y) == 0:
        return ""
    if len(x) == 1:
        return x if x in y else ""

    mid = len(x) // 2
    x_left, x_right = x[:mid], x[mid:]

    l_score = _lcs_score(x_left, y)
    r_score = _lcs_score(x_right[::-1], y[::-1])

    split = max(range(len(y) + 1), key=lambda j: l_score[j] + r_score[len(y)-j])

    y_left, y_right = y[:split], y[split:]

    return _hirschberg(x_left, y_left) + _hirschberg(x_right, y_right)


def _lcs_score(a: str, b: str):
    prev = [0] * (len(b) + 1)
    for char in a:
        curr = [0]
        for j, bchar in enumerate(b, start=1):
            if char == bchar:
                curr.append(prev[j-1] + 1)
            else:
                curr.append(max(curr[-1], prev[j]))
        prev = curr
    return prev