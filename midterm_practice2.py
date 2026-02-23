def get_divisors_number(num):
    """
    Return a list of all the divisors of n
    :param num: the number to check
    :return: list of all divisors of num
    """
    divisors = []
    for i in range(1, num//2 + 1):
        if num % i == 0:
            divisors.append(i)
    divisors.append(num)
    return divisors

print(get_divisors_number(100))
