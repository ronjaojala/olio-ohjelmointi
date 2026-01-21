def count_negative_numbers(numbers):
    negative_count = 0
    for n in numbers:
        if n < 0:
            negative_count += 1
    return negative_count


def count_even_numbers(numbers):
    even_count = 0
    for n in numbers:
        if n % 2 == 0:
            even_count += 1
    return even_count


def sum_positive_divisible_by_three(numbers):
    total = 0
    for n in numbers:
        if n > 0 and n % 3 == 0:
            total += n
    return total


def read_numbers_until_zero():
    numbers = []
    while True:
        number = int(input("Anna kokonaisluku (0 lopettaa): "))
        if number == 0:
            break
        numbers.append(number)
    return numbers


def main():
    numbers = read_numbers_until_zero()

    neg = count_negative_numbers(numbers)
    even = count_even_numbers(numbers)
    sum_div3 = sum_positive_divisible_by_three(numbers)

    print("Negatiivisten lukujen määrä:", neg)
    print("Parillisten lukujen määrä:", even)
    print("Positiivisten kolmella jaollisten lukujen summa:", sum_div3)


main()
