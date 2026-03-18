x = int(input (" Ingresa primer número "))
y = int(input (" Ingresa segundo número "))
if (x==0) or (y>0):
    if x==0:
        print("No se puede dividir por 0" )
    else:
        y = y // x
else:
   x = y + 2 
print(x)
print(y)