def filter_even(nums):
    """Возвращает новый список, содержащий только чётные числа из переданного списка."""
    res = []
    for n in nums:
        if n % 2 == 0:
            res.append(n)
    return res
