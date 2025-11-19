# trabalho de Logica, Algoritmos e Programacao de Computadores
# calculadora simples em Python

saida = ''

# craindo as funcoes basicas da calculadora(operadores)
def adicao(x, y):
    return x + y
def subtracao(x, y):
    return x - y
def multiplicacao(x, y):
    return x * y
def divisao(x, y): #fazendo a validacao para divisao por zero
    if y == 0:
        return 'Erro: Divisao por zero'
        print('Erro: Divisao por zero')
    elif x == 0: #validação para quando o numerador for zero
        return 0
    else:
        return int (x / y) #retornando um valor inteiro

def calculadora(N1, N2, operacao): #funcao principal da calculadora
    if operacao == '+': #verificando qual operacao sera realizada
        return adicao(N1, N2)
    elif operacao == '-':
        return subtracao(N1, N2)
    elif operacao == '*':
        return multiplicacao(N1, N2)
    elif operacao == '/':
        return divisao(N1, N2)
    else:
        return 'Operacao invalida'
    
while saida.lower() != 's': #loop principal do programa
        N1 = int(input('Digite o primeiro numero: ')) #solicitando o primeiro numero
        operacao = input('Digite a operacao (+, -, *, /): ') #solicitando a operacao
        if operacao not in ['+', '-', '*', '/']: #validando a operacao caso seja invalida
            print('Operacao invalida. Tente novamente.') 
            continue
        N2 = int(input('Digite o segundo numero: ')) #solicitando o segundo numero
        resulatado = calculadora(N1, N2, operacao) #chamando a funcao principal da calculadora
        print ('Resultado: ', resulatado) 
        saida = input('Deseja sair? (s/n): ') #perguntando se o usuario deseja sair
        if saida == 's':
            print('Programa encerrado.') 
        elif saida == 'n':
            continue
# fim do programa
    



