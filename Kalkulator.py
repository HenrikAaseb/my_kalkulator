start = True
while start:
    Number1 = input("tall1")
    Number2 = input("tall2")
    op = input("velg operasjon (+, -, *, /, **, %, exit): ")

    if op == "exit":
        print("Avslutter programmet.")
        start = False
    elif op == "+" :
        resultat = float(Number1) + float(Number2) 
        print (resultat)
    elif op == "-" :
        resultat = float(Number1) - float(Number2)
        print (resultat)
    elif op == "*" :
        resultat = float(Number1) * float(Number2)
        print (resultat)
    elif op == "/" :
        resultat = float(Number1) / float(Number2)
        print (resultat)
    elif op == "**" :
        resultat = float(Number1) ** float(Number2)
        print (resultat)
    elif op == "%" :
        resultat = float(Number1) % float(Number2)
        print (resultat)

