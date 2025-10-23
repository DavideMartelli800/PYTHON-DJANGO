#caso 1: perdita di riferimento
print ("caso 1: perdo riferimento lista")
a = [1,2,3]
b = a # b "punta" all'oggetto a cui punta anche a 
print (f"a: {a}, b : {b}")

#riassegniamo a 
a = [4,5,6] # a punta ad un altro oggetto
print ("dopo la riassegniazionee di a:")
print (f"a: {a}, b : {b}")
