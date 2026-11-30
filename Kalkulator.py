Number1 = input("tall1")
Number2 = input("tall2")
op = input("velg operasjon (+, -, *, /): ")

if op == "+" :
    resultat = int(Number1) + int(Number2) 
    print (resultat)
elif op == "-" :
    resultat = int(Number1) - int(Number2)
    print (resultat)
elif op == "*" :
    resultat = int(Number1) * int(Number2)
    print (resultat)
elif op == "/" :
    resultat = int(Number1) / int(Number2)
    print (resultat)