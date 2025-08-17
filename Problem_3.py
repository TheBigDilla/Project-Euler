num = 600851475143      
factors = []           

i = 2                   
while i * i <= num:     # Schleife läuft, solange i*i <= num (Effizienzsteigerung)
    if num % i == 0:    # Prüft, ob i ein Teiler von num ist
        factors.append(i)   # Wenn ja, i als Faktor speichern
        num //= i           # num durch i teilen, um weiter zu faktorisieren
    else:
        i += 1              # Wenn i kein Teiler ist, nächsten Wert testen
if num > 1:             # Falls nach der Schleife noch ein Faktor übrig ist
    factors.append(num)     

print(factors)          