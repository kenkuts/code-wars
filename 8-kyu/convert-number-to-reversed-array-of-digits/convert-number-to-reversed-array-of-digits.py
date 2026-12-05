def digitize(n):
    num = str(n)
    return [int(num) for num in list(reversed(num))]