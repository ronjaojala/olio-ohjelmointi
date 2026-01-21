import random

# Kysy 10 numeroa
numbers = []
print("Anna 10 numeroa:")
for i in range(10):
    num = float(input(f"Numero {i+1}: "))
    numbers.append(num)

# Kysy 10 merkkijonoa
strings = []
print("\nAnna 10 merkkijonoa:")
for i in range(10):
    text = input(f"Merkkijono {i+1}: ")
    strings.append(text)

# Tulosta alkuperäiset listat
print("\nAlkuperäinen numerolista:")
print(numbers)

print("\nAlkuperäinen merkkijonolista:")
print(strings)

# Järjestä listat
numbers.sort()
strings.sort()

print("\nNumerot pienimmästä suurimpaan:")
print(numbers)

print("\nMerkkijonot aakkosjärjestyksessä:")
print(strings)

# Korvaa numerot satunnaisilla luvuilla
for i in range(len(numbers)):
    numbers[i] = random.randint(0, 100)

print("\nNumerolista satunnaisilla luvuilla:")
print(numbers)

