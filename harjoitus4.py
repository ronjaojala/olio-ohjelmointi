def count_negative_numbers():
    negative_count = 0

    while True:
        number = int(input("Anna kokonaisluku (0 lopettaa): "))

        if number == 0:
            break

        if number < 0:
            negative_count += 1

    return negative_count


def main():
    result = count_negative_numbers()
    print("Negatiivisten lukujen määrä:", result)


main()
