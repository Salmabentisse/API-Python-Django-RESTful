def roman_to_int(s):
    # Dictionnaire des valeurs romaines
    roman_dict = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }

    total = 0
    prev_value = 0

    # Parcours des caractères de droite à gauche
    for char in reversed(s):
        value = roman_dict[char]
        if value < prev_value:
            total -= value  # Cas de soustraction
        else:
            total += value
        prev_value = value

    return total

# Version interactive
chaine = input("Tape un chiffre romain : ")
print("Le nombre entier est :", roman_to_int(chaine))
