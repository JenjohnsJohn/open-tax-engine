def add_rate(base, basis_points):
    if any(type(n) != int or n < 0 for n in (base, basis_points)):
        raise ValueError("expected nonnegative integers")
    extra = (base * basis_points + 5000) // 10000
    return extra, base + extra
