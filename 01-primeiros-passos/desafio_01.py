# **Coleta e amostragem de dados**
"""

#1
nome = input("Digite seu nome: " )
print(f"Olá, {nome}!")

#2
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
print(f"Olá {nome}, você tem {idade} anos!")

#3
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite a sua altura em metros: "))
print(f"Olá {nome}! Você tem {idade} anos, e mede {altura} metros!")

"""# **Calculadora com operadores**


"""

#1 SOMA c/2 numeros
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
soma = a + b
print(f"A soma de {a} + {b} é igual a {soma}")

#2 SOMA c/3 numeros
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
c = float(input("Digite o terceiro número: "))
soma = a + b + c
print(f"A soma de {a} + {b} + {c} é igual a {soma}")

#3 Subtração
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
subtracao = a - b
print(f"A subtração de {a} - {b} é igual a {subtracao}")

#4 Multiplicação
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
multiplicacao = a * b
print(f"A multiplicação de {a} * {b} é igual a {multiplicacao}")

#5 Divisão
a = float(input("Digite o primeiro número(numerador): "))
b = float(input("Digite o segundo número(denominador, não pode ser 0): "))
divisao = a / b
print(f"A divisão de {a} por {b} é igual a {divisao}")

#6 Exponencial
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
exponencial = a ** b
print(f"A exponencial de {a} elevado a {b} é igual a {exponencial}")

#7 Divisão inteira
a = float(input("Digite o primeiro número(numerador): "))
b = float(input("Digite o segundo número(denominador, não pode ser 0): "))
divisao_inteira = a // b
print(f"A divisão inteira de {a} por {b} é igual a {divisao_inteira}")

#8 Resto da divisão
a = float(input("Digite o primeiro número(numerador): "))
b = float(input("Digite o segundo número(denominador, não pode ser 0): "))
resto = a % b
print(f"O resto da divisão de {a} por {b} é igual a {resto}")

#9 Média de notas
a = float(input("Digite a primeira nota: "))
b = float(input("Digite a segunda nota: "))
c = float(input("Digite a terceira nota: "))
media = (a + b + c) / 3
print(f"A média das notas é {media:.2f}")

#10 Média ponderada
n1 = 5
n2 = 12
n3 = 20
n4 = 15
p1 = 1
p2 = 2
p3 = 3
p4 = 4
media = (n1 * p1 + n2 * p2 + n3 * p3 + n4 * p4) / (p1 + p2 + p3 + p4)
print(f"A média ponderada é {media}")

"""# **Editando textos**"""

#1
frase = "teste em python"
print(frase)

#2
frase = input("Digite uma frase: ")
print(frase)

#3
frase = input("Digite uma frase: ")
print(frase.upper())

#4
frase = input("Digite uma frase: ")
print(frase.lower())

#5
frase = "  teste em python  "
print(frase.strip())

#6
frase = input("Digite uma frase: ")
print(frase.strip())

#7
frase = input("Digite uma frase: ")
print(frase.strip().lower())

#8
frase = input("Digite uma frase: ")
print(frase.replace("e","f"))

#9
frase = input("Digite uma frase: ")
print(frase.replace("a","@"))

#10
frase = input("Digite uma frase: ")
print(frase.replace("s","$"))
