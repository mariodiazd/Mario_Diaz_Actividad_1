def lcs_length(x: str, y: str) -> int:
    return _lcs(x, y, len(x), len(y))

def _lcs(x: str, y: str, i: int, j: int) -> int:
    if i == 0 or j == 0:
        return 0
    if x[i-1] == y[j-1]:
        return 1 + _lcs(x, y, i-1, j-1)
    return max(
        _lcs(x, y, i-1, j),
        _lcs(x, y, i, j-1)
    )