def main():

    prime20 = [1,2,3,5,7,11,13,17,19]   
    faktoren_gesamt = []
    
    for i in range(2,21):
        faktoren_gesamt.append(primfaktor(i))
    #print(faktoren_gesamt)
    
    aufzaehlung = kgV(faktoren_gesamt)
    print(produkt_kgV(aufzaehlung))


def primfaktor(x):
    factors = []

    i = 2
    while i * i <= x:     # Schleife läuft, solange i*i <= num (Effizienzsteigerung)
        if x % i == 0:    # Prüft, ob i ein Teiler von num ist
            factors.append(i)   # Wenn ja, i als Faktor speichern
            x //= i           # num durch i teilen, um weiter zu faktorisieren
        else:
            i += 1              # Wenn i kein Teiler ist, nächsten Wert testen
    if x > 1:             # Falls nach der Schleife noch ein Faktor übrig ist
        factors.append(x)     

    return factors

def kgV(primfactors):
    #input list with primfactors, multiples allowed
    count_prim_ges = {}
    
    for prim_list in primfactors:
        for num in prim_list:
            if num not in count_prim_ges:
                count_prim_ges[num] = 1
                
            count = prim_list.count(num)
            if count > count_prim_ges[num]:
                count_prim_ges[num] = count
            
    return count_prim_ges


def produkt_kgV(amount_prim):
    
    prod = 1
    for number in amount_prim:
        prod *= number ** amount_prim[number]

    return prod

if __name__ == '__main__':
    main()
