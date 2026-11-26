# A instrução de atribuição do Python é o =, como aprendemos nos capitulos iniciais do livro.
# A atribuição foi construída de forma a evitar alguns problemas que ocorrem em outras linguagens,
# em que a atribuição retorna um valor.
# Em Python, ao utilizarmos o = dentro de um if, temos um erro.

# a = 5

# if a = 6:
#    SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?

# Vejamos o exemplo clássico de uso do :=, primeiro sem o utilizarmos:

# soma = 0.0
# valor = input("Digite fim para terminar ou um número para somar: ")

# while valor != "fim":
#     soma += float(valor)
#     valor = input("Digite fim para terminar ou um número para somar: ")

# print(f"A soma é: {soma}")

# Usando o Walrus:

soma = 0.0
while (valor := input("Digite fim para terminar ou um número para somar: ")) != "fim":
    soma += float(valor)
print(f"A soma é: {soma}")

# Vejamos outro exemplo:

texto = input("Digite uma frase: ")

if (tamanho := len(texto)) > 10:
    print("Você digitou mais de 10 caracteres")
    
elif tamanho > 5:
    print("Você digitou mais de 5 caracteres")
    
else:
    print("Você digitou muito pouco")
