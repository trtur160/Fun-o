### retornar número ###
def somar(a, b):
    return a + b

def multiplicar(x, y):
    return x * y

def main():
 somar(3, 4)
 

 return(multiplicar(somar(5, 6), 3))

resultadof = main()


print("O resultado da função def é",resultadof)

### retornar String ###
def saudaçao():
   return("Bem demais!!!")
repetir = saudaçao()

print(repetir)

### Apenas imprimir ###
def saudaçao():
   print("Artur!!!")

saudaçao()

######################################

def incrementar(cont):
   cont += 1
   print(f"O valor do contador dentro da função: {cont}")

incrementar()
print(f"Fora da função: {cont}")