##################### Função ####################

def saudacao():
    ## local que sera permitido indentação.
    print("Olá, seja bem-vindo!")

   ## usando a função def podesse inserir uma variavel
def saudacao(nome):
    ## local que sera permitido indentação.
    print("Olá, seja bem-vindo!",nome)

saudacao("Artur")

def soma(numero1, numero2):
    ## só podera ser rodado caso use o 'return'
    return numero1 + numero2

media = soma(5,3)/2

###################################################

## maneira de importar blibliotecas 
import math

print(math.sqrt(1000))

## maneira de criar uma função com um calculo
def raiz(numero):
    return numero ** 0.5
print(raiz)