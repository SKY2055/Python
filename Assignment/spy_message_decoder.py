scrambled = "##gnimmargorP nohtyP evoL##"

cleaned_scrambled = scrambled.strip().replace("#", "")
x = cleaned_scrambled[::-1]

letter = "o"

count = cleaned_scrambled.count(letter)

print(f"\nCleaned scrambled message: {cleaned_scrambled}")
print(f"\nFinal cleaned message: {x}")
print(f"\nThe letter {letter} appears {count} times.")
print(f"\n")