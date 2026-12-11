def find_nearest_vowel(letter: str) -> str:
    if not isinstance(letter, str) or len(letter) != 1 or not ("a" <= letter <= "z"):
        return "faqat bitta kichik harf bo'lishi kerak"

    vowels = ["a", "e", "i", "o", "u"]
    if letter in vowels:
        return letter

    nearest_vowel = vowels[0]
    min_distance = abs(ord(letter) - ord(vowels[0]))

    for vowel in vowels[1:]:
        distance = abs(ord(letter) - ord(vowel))
        if distance < min_distance:
            min_distance = distance
            nearest_vowel = vowel

    return nearest_vowel



print(find_nearest_vowel(input(">>>")))