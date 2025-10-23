#conversione base numerica di un numero inserito da input in binario, ottale e esadecimale

numero_decimale = int (input("inserisci un intero in base decimale"))

#conversione in binario
numero_binario =bin (numero_decimale)
print ("numero binario", numero_binario)

#conversione in ottale
numero_ottale =oct (numero_decimale)
print ("numero ottale", numero_ottale)

#conversione in esadecimale
numero_hex =hex (numero_decimale)
print ("numero hex", numero_hex)

'''
conversione in base binaria custom
'''

def conversione_base_binaria (numero):
    risultato = ""

    #eseguiam la conversione manuale
    while numero > 0:
        resto = numero % 2
        risultato = str(resto) + risultato
        numero  //= 2
    
    print (risultato)

conversione_base_binaria (10)


