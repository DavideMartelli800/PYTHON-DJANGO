#somma di una serie di parole interi fino a quando l'utente non inserisce lo 0

somma = 0

while True:
    numero = int (input("inserisci un valorre intero, se 0 esci dal programma"))
    if numero == 0:
        break
    #somma = somma + numero
    somma += numero

print ("somma risultante", somma)

# con f-string
#print 