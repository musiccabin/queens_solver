def is_valid(candidate, queens):
    r, c = candidate

    for qr, qc in queens:

        # Same row or column
        if qr == r or qc == c:
            return False

        # Diagonal adjacency
        if abs(qr - r) == 1 and abs(qc - c) == 1:
            return False

        # Same colour region
        if get_region(r, c) == get_region(qr, qc):
            return False

    return True