# In this lab I will practice the basics of Python by building a small app that creates a number pattern.
def number_pattern(n):
    if isinstance(n, bool) or not isinstance(n, int):
        return "Argument must be an integer value."
    elif n <= 0:
        return "Argument must be an integer greater than 0."
    else:
        num = list(range(1, n+1))
        result = ""
        for number in num:
            result += str(number) + " "
        return result.strip()

print(number_pattern(4))
print(number_pattern(12))