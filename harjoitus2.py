import random

# Lista numerot
numbers = []
print("Anna 10 numeroa:")

for i in range(10):
    num = input(f"Anna numero {i+1}: ")
    numbers.append(num)

# Lista merkkijonot
strings = []
print("\nAnna 10 merkkijonoa:")

for i in range(10):
    text = input(f"Anna merkkijono {i+1}: ")
    strings.append(text)

# Tulostetaan alkuperäiset listat
print("\nAlkuperäinen numerolista:")
print(numbers)

print("\nMerkkijonolista:")
print(strings)

# Korvataan numerolistan arvot satunnaisilla numeroilla
for i in range(len(numbers)):
    numbers[i] = random.randint(0, 100)

print("\nNumerolista satunnaisilla luvuilla täytettynä:")
print(numbers)
