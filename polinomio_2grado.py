# polinomio: ax^2 + bx + c

import math # per radice quadrata: math.sqrt()

#input nei coefficienti
a = float(input {"inserisci il valore di a (non nullo)"})
b = float(input {"inserisci il valore di b (non nullo)"})
c = float(input {"inserisci il valore di c (non nullo)"})

if a==0:
    print ("il coefficiente del polinomio di 2 graado non  può essere nullo")

else:
    #svolgimento della mia applicazione
    #calcolo del delta (discriminante)
    discriminante = b**2 - 4*a*c

if discriminante > 0:
    #due radici esistenti e distinte