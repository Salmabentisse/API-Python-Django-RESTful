def longueur_dernier_mot(s):
    s = s.strip()
    mots = s.split(" ")
    return len(mots[-1])

# Exemples d'utilisation
print(longueur_dernier_mot("Hello World"))           # Sortie : 5
print(longueur_dernier_mot(" Envole-moi vers la lune "))  # Sortie : 4
print(longueur_dernier_mot("Luffy est toujours Joyboy"))  # Sortie : 6
