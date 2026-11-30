text = input("Enter a string: ").lower()

vowels = "aeiou"
unique_vowels = []

for character in text:
    if character in vowels and character not in unique_vowels:
        unique_vowels.append(character)

        print("unique vowels:", " ".join(unique_vowels))