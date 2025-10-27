
temp = input("Saisissez la température à convertir (ex: 45F, 102C) : ")

value = float(temp[:-1]) 
unit = temp[-1].upper()   

if unit == "C":
    converted = (value * 9/5) + 32
    print(f"La température en Fahrenheit est de {converted:.1f} degrés.")
elif unit == "F":
    converted = (value - 32) * 5/9
    print(f"La température en Celsius est de {converted:.1f} degrés.")
else:
    print("Unité non reconnue ! Utilisez C ou F.")
