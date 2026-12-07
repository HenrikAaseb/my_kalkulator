def formater_tall(tall):
    if tall.is_integer():
        return str(int(tall))
    return str(tall)


forrige_svar = None

while True:
    operasjon = input("Velg operasjon (+, -, *, /, **, %), eller skriv 'exit' for å avslutte: ")
    if operasjon == "exit":
        print("Avslutter programmet.")
        break

    try:
        if forrige_svar is not None:
            tall1_valg = input(
                f"Vil du bruke forrige svar ({formater_tall(forrige_svar)}) eller skrive et nytt første tall? "
                "(forrige/nytt): "
            ).lower()
            if tall1_valg == "forrige":
                tall1 = forrige_svar
            elif tall1_valg == "nytt":
                tall1 = float(input("Skriv inn det første tallet: "))
            else:
                print("Du må velge 'forrige' eller 'nytt'.")
                continue
        else:
            tall1 = float(input("Skriv inn det første tallet: "))

        tall2 = float(input("Skriv inn det andre tallet: "))
    except ValueError:
        print("Du må skrive inn to gyldige tall.")
        continue


    if operasjon == "+":
        resultat = tall1 + tall2
    elif operasjon == "-":
        resultat = tall1 - tall2
    elif operasjon == "*":
        resultat = tall1 * tall2
    elif operasjon == "/":
        if tall2 == 0:
            print("Kan ikke dele på null.")
            continue
        resultat = tall1 / tall2
    elif operasjon == "**":
        resultat = tall1 ** tall2
    elif operasjon == "%":
        resultat = tall1 * tall2 / 100
    else:
        print("Ugyldig operasjon.")
        continue

    if operasjon == "%":
        print(f"{formater_tall(tall1)} prosent av {formater_tall(tall2)} = {formater_tall(resultat)}")
    else:
        print(
            f"{formater_tall(tall1)} {operasjon} {formater_tall(tall2)} "
            f"= {formater_tall(resultat)}"
        )
    exit_valg = input("Vil du avslutte programmet? (ja/nei): ").lower()
    if exit_valg == "ja":
        print("Avslutter programmet.")
        break
    forrige_svar = resultat
