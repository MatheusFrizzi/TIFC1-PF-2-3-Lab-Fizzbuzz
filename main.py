numero = 0
Maximo = 1000
while(numero < Maximo):
    numero = numero + 1
    if(numero % 3 == 0 and numero % 5 == 0):
        print("Fizzbuzz")
       
    elif(numero % 3 == 0):
     print("Fizz")
    
    elif(numero % 5 == 0):
        print("Buzz")
       
    else:
       print(numero)
       

