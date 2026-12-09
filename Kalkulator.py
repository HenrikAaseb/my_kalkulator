def formater_tall(tall):
    if tall.is_integer():
        return str(int(tall))
    return str(tall)


forrige_svar = None
historikk = []
while True:
    print("\nMeny:")
    print("1. Gjør en utregning")
    print("2. Vis historikk")
    print("3. Tøm historikk")
    print("4. Avslutt")
    menyvalg = input("Velg et menypunkt: ").lower()

    if menyvalg == "4" or menyvalg == "exit":
        print("Avslutter programmet.")
        break

    if menyvalg == "2":
        if historikk:
            print("Historikk:")
            for nummer, utregning in enumerate(historikk, start=1):
                print(f"{nummer}. {utregning}")
        else:
            print("Historikken er tom.")
        continue

    if menyvalg == "3":
        historikk.clear()
        print("Historikken er tømt.")
        continue

    if menyvalg != "1":
        print("Ugyldig menypunkt.")
        continue

    operasjon = input("Velg operasjon (+, -, *, /, **, %): ")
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
        utregning = (
            f"{formater_tall(tall1)} prosent av {formater_tall(tall2)} "
            f"= {formater_tall(resultat)}"
        )
    else:
        utregning = (
            f"{formater_tall(tall1)} {operasjon} {formater_tall(tall2)} "
            f"= {formater_tall(resultat)}"
        )
    print(utregning)
    historikk.append(utregning)
    forrige_svar = resultat
