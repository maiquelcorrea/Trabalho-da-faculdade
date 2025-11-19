# Microatividade 3: Descrever a utilização da estrutura de repetição while em Python

entrada_idade = ''
# estrutura de repetição while
# verificando a idade até que seja maior ou igual a 18

while str(entrada_idade) != '0':
    entrada_idade = int(input("Digite sua idade (ou 0 para sair): "))
    print("Numero digitado:", entrada_idade)
print("Programa encerrado.")
# Neste código, a estrutura de repetição 'while' é utilizada para continuar solicitando a idade do usuário até que ele digite '0'.
# A condição do loop é que a variável 'entrada_idade' seja diferente de '0'.
# Enquanto essa condição for verdadeira, o loop continuará executando, permitindo que o usuário insira sua idade repetidamente.
# Quando o usuário digita '0', a condição se torna falsa, e o loop é encerrado, finalizando o programa.
# A estrutura 'while' é útil quando não sabemos de antemão quantas vezes precisamos repetir um bloco de código,
# permitindo que o loop continue até que uma condição específica seja atendida.

# fim do programa.