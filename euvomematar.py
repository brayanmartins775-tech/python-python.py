print("ola,mundo")

nome = input("Digite seu nome: ")
idade = input("Digite sua idade: ")
cidade = input("Digite sua cidade: ")
print("\n--- APRESENTAÇÃO ---")
print("Olá! Meu nome é", nome)
print("Tenho", idade, "anos.")
print("Moro na cidade de", cidade)
nome = input("digite seu nome: ")
print("Olá,", nome, "seja bem-vindo(a)!")

print("Digite sua idade: ")
idade = int(input(""))
print("Você tem", idade, "anos.")

print("digite um numero:")
num1 = int(input(""))
print("digite outro numero:")
num2 = int(input(""))
soma = num1 + num2
print("A soma dos numeros é:", soma)

print("Digite um numero:")
num1 = int(input(""))
print("digite outro numero:")
num2 = int(input(""))
soma = num1 + num2
multiplicacao = num1 * num2
subtracao = num1 - num2
divisao = num1 / num2
print("A soma dos numeros é:", soma)
print("A multiplicação dos numeros é:", multiplicacao)
print("A subtração dos numeros é:", subtracao)
print("A divisão dos numeros é:", divisao)

num1 = int(input("Digite um numero: "))
resultado = num1 * 2
print("O dobro do numero é:", resultado)

print("Digite um numero: ")
num1 = int(input(""))
triplo = num1 * 3
metade = num1 / 2
print("O triplo do numero é:", triplo)
print("A metade do numero é:", metade)

print("digite seu nome: ")
nome = input("")
print("digite seu sobrenome: ")
sobrenome = input("")
print("Olá,", nome, sobrenome, "seja bem-vindo(a)!")

print("digite seu ano de nascimento: ")
ano_nascimento = int(input(""))
idade = 2026 - ano_nascimento
print("Você tem", idade, "anos.")

print("digite uma quantidade de metros: ")
metros = float(input(""))
centimetros = metros * 100
milimetros = metros * 1000
print("A quantidade em centimetros é:", centimetros)
print("A quantidade em milimetros é:", milimetros)

print("digite uma quantidade de minutos: ")
minutos = int(input(""))
segundos = minutos * 60
print("A quantidade de segundos é:", segundos)

print("digite uma quantidade de horas: ")
horas = int(input(""))
minutos = horas * 60
print("A quantidade de minutos é:", minutos)

print("digite uma temperatura em graus celsius para converter em fahrenheit: ")
celsius = float(input(""))
fahrenheit = (celsius * 9/5) + 32
print("A temperatura em fahrenheit é:", fahrenheit)

print("digire uma quantidade de dinheiro em reais para converter em dolares: ")
cotacao_dolar = 5.25
reais = float(input(""))
dolares = reais / cotacao_dolar
print("A quantidade em dolares é:", dolares)

print("digite o tamango de um quadrado:")
lado = float(input(""))
area = lado * lado
print("A area do quadrado é:", area)

print("digite o tamanho de um retangulo:")
comprimento = float(input("comprimento:"))
altura = float (input("altura:"))
area = comprimento * altura
print("a area do retangulo é:", area)

print("digite o tamanho de um triangulo:")
base = float(input("base:"))
altura = float(input("altura:"))
area = (base * altura) / 2
print("a area do triangulo é:", area)

raio = float(input("digite o raio de um circulo:"))
area = 3.14 * (raio * raio)
print("a area do circulo é:", area)

print("para calcular o perimetro de um retangulo, digite a largura e a altura:")
largura = float(input("largura:"))
altura_perimetro = float(input("altura:"))
perimetro = 2 * (largura + altura_perimetro)
print("o perimetro do retangulo é:", perimetro)

print("para calcular a area de um retangulo, digite o comprimento e a altura:")
comprimento = float(input("comprimento:"))
altura = float(input("altura:"))
area = comprimento * altura
print("a area do retangulo é:", area)

print("para calcular a media de 3 notas, digite-as a seguir:")
nota1 = float(input("primeira nota:"))
nota2 = float(input("segunda nota:"))
nota3 = float(input("terceira nota:"))
media = (nota1 + nota2 + nota3) / 3
print("a media das notas é:", media)

print("para saber seu salario bruto, digite o valor recebido por hora e as horas trabalhadas no mes:")
valor_hora = float(input("valor recebido por hora:"))
horas_trabalhadas = float(input("quantidade de horas trabalhadas por mes:"))
salario_bruto = valor_hora * horas_trabalhadas
print("seu salario bruto é:", salario_bruto)

print("para saber a diferença de 10% a mais de seu salario, digite seu salario:")
salario = float(input("salario:"))
diferenca = salario * 0.10
print("a diferença é:", diferenca)
print("sendo que antes era:", salario, "e agora é:", salario + diferenca)

print("para saber quanto que o desconto de 15% em um produto, digite o valor do produto:")
valor_produto = float(input("valor do produto:"))
desconto = valor_produto * 0.15
print("o desconto é:", desconto)
print("o valor com desconto é:", valor_produto - desconto)

print("para saber quanto que cada parcela de um produto custa, digite o valor do produto e a quantidade de parcelas:")
valor_produto = float(input("valor do produto:"))
quantidade_parcelas = int(input("quantidade de parcelas:"))
valor_parcela = valor_produto / quantidade_parcelas
print("o valor de cada parcela é:", valor_parcela)

print("para saber seu IMC, digite seu peso e sua altura:")
Vpeso = float(input("peso:"))
Valtura = float(input("altura:"))
imc = Vpeso / (Valtura * Valtura)
print("seu IMC é:", imc)

print("digite duas notas, a primeira tera peso 2 e a segunda peso 3, para calcular a media ponderada:")
N1 = float(input("primeira nota:"))
N2 = float(input("segunda nota:"))
media_ponderada = (N1 * 2 + N2 * 3) / 5
print("a media ponderada é:", media_ponderada)

print("digite dois numeros para saber o quociente e o resto da divisão do primeiro pelo segundo:")
num1 = float(input("primeiro numero:"))
num2 = float(input("segundo numero:"))
quociente = num1 / num2
resto = num1 % num2
print("o quociente é:", quociente)
print("o resto é:", resto)

print("digite um numero inteiro e saiba o sucessor e o antecessor dele:")
num = int(input("numero:"))
print("o sucessor é:", num + 1)
print("o antecessor é:", num - 1)

print("potenciação: digite a base e o expoente:")
base = float(input("base:"))
expoente = float(input("expoente:"))
potencia = base ** expoente
print("o resultado da potenciação é:", potencia)

#Block 3 "condicionais"

print("digite um numero para saber se ele é positivo ou negativo")
num = float(input("numero:"))
if num > 0:
    print("o numero é positivo")
elif num < 0:
    print("o numero é negativo")
else:
    print("o numero é zero")

print("digite sua idade:")
idade = int(input("idade:"))
if idade >= 18:
    print("você é maior de idade")
else:
    print("você não é maior de idade")

print("digite um numero para saber se ele é par ou impar:")
num = int(input("numero:"))
if   num % 2 == 0:
    print("o numero é par")
else:
    print("o numero é impar")

print("digite dois numeros e ver qual é o maior:")
num1 = float(input("primeiro numero:"))
num2 = float(input("segundo numero:"))
if num1 > num2:
    print("o maior numero é:", num1)
elif num2 > num1:
    print("o maior numero é:", num2)
else:
    print("os numeros são iguais")

print("digite tres numeros e ver qual é o maior:")
num1 = float(input("primeiro numero:"))
num2 = float(input("segundo numero:"))
num3 = float(input("terceiro numero:"))
if num1 >= num2 and num1 >= num3:
    print("o maior numero é:", num1)
elif num2 >= num1 and num2 >= num3:
    print("o maior numero é:", num2)
else:
    print("o maior numero é:", num3)


print("digite tres numeros e ver qual é o menor:")
num1 = float(input("primeiro numero:"))
num2 = float(input("segundo numero:"))
num3 = float(input("terceiro numero:"))
if num1 <= num2 and num1 <= num3:
    print("o menor numero é:", num1)
elif num2 <= num1 and num2 <= num3:
    print("o menor numero é:", num2)
else:
    print("o menor numero é:", num3)

print("digite dois numeros e ver qual é o maior e o menor:")
num1 = float(input("primeiro numero:"))
num2 = float(input("segundo numero:"))
if num1 > num2:
    print("o maior numero é:", num1)
    print("o menor numero é:", num2)
elif num2 > num1:
    print("o maior numero é:", num2)
    print("o menor numero é:", num1)
else:
    print("os numeros são iguais")

print("qual a nota final do aluno? (minima de 6 para passar)")
nota = float(input("nota:"))
if nota >= 6:
    print("Aprovado")
else:
    print("o aluno não passou")

print("para saber se este aluno esta aprovado, de recuperação ou reprovado, digite a nota final do aluno:")
nota = float(input("nota:"))
if nota >= 7:
    print("o aluno esta aprovado")
elif nota >= 5:
    print("o aluno esta de recuperação")
else:
    print("o aluno esta reprovado")

print("digite a idade de uma pessoa para saber se ela é criança, adolescente, adulto ou idoso:")
idade = int(input("idade:"))
if idade < 12:
    print("a pessoa é uma criança")
elif idade < 18:
    print("a pessoa é um adolescente")
elif idade < 60:
    print("a pessoa é um adulto")
else:
    print("a pessoa é um idoso")

print("qual a senha?")
senha = input("senha:")
if senha == "157911":
    print("acesso permitido")
else:
    print("acesso negado")

print("login: ")
login = input("login:")
if login == "admin":
    print("senha: ")
    senha = input("senha:")
    if senha == "admin123":
        print("acesso permitido")
    else:
        print("acesso negado")

print("escreva um numero para saber se é possivel multiplica-lo por 5:")
num = float(input("numero:"))
if num % 1 == 0:  # Verifica se o numero é inteiro
    print("é possivel multiplica-lo por 5")
else:
    print("não é possivel multiplica-lo por 5")

print("digite um numero para saber se ele é divisivel por 3 e 5:")
num = float(input("numero:"))
if num % 3 == 0 and num % 5 == 0:
    print("o numero é divisivel por 3 e 5")
else:
    print("o numero não é divisivel por 3 e 5") 

print("digite um ano para saber se ele é bissexto:")
ano = int(input("ano:"))
if ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0):
    print("o ano é bissexto")
else:
    print("o ano não é bissexto")

print("desconto por valor(se o valor for pelo menos 200 aplicar desconto de 10%)")
num = float(input("valor do produto:"))
if num >= 200:
    desconto = num * 0.10
    valor_final = num - desconto
    print("o valor com desconto é:", valor_final)
else:
    print("o valor não tem desconto, o valor é:", num)

print("digite o valor da compra; a partir de 150, o frete e gratis, abaixo disso custa 20 reais:")
valor_compra = float(input("valor da compra:"))
if valor_compra >= 150:
    print("frete gratis, o valor total da compra é:", valor_compra)
else:
    valor_total =  valor_compra + 20
    print("frete de 20 reais, o valor total da compra é:", valor_total)

print("digite dois valores e uma operação, caso seja soma, subtração, multiplicação ou divisão e caso seja 0 dividido por 0 seja incalculavel, o programa ira calcular o resultado:")
num1 = float(input("primeiro valor:"))
num2 = float(input("segundo valor:"))
operacao = input("digite a operação (+, -, *, /):")
if operacao == "+":
    resultado = num1 + num2
    print("o resultado da soma é:", resultado)
elif operacao == "-":
    resultado = num1 - num2
    print("o resultado da subtração é:", resultado)
elif operacao == "*":
    resultado = num1 * num2
    print("o resultado da multiplicação é:", resultado)
elif operacao == "/":
    if num2 != 0:
        resultado = num1 / num2
        print("o resultado da divisão é:", resultado)
    else:
        print("erro: divisão por zero não é permitida")

print("digite tres numeros e sera descoberto se estes numeros são possiveis de formar um triangulo, caso seja possivel, sera calculado o tipo de triangulo que é:")
a = float(input("primeiro numero:"))
b = float(input("segundo numero:"))
c = float(input("terceiro numero:"))
if a + b > c and a + c > b and b + c > a:
    print("é possivel formar um triangulo")
    if a == b and b == c:
        print("o triangulo é equilatero")
    elif a == b or a == c or b == c:
        print ("o triangulo é isosceles")
    else:
        print("o triangulo é escaleno")

print("digite seu salario para saber se sua faixa é isenta ou tributavel, caso seja tributavel, sera calculado o valor do imposto de renda a ser pago(se for abaixo de 2000 é isento, de 2001 a 4000 é de 10% e acima de 4000 é de 20%):")
salario = float(input("salario:"))
if salario <= 2000:
    print("sua faixa é isenta de imposto de renda")
elif salario <= 4000:
    imposto = salario * 0.10
    print("sua faixa é tributavel, o valor do imposto de renda a ser pago é:", imposto)
else:
    imposto = salario * 0.20
    print("sua faixa é tributavel, o valor do imposto de renda a ser pago é:", imposto)

#bloco 4: repetição: while e for 

print("contagem de 1 a 10:")
for i in range(1, 11):
    print(i)

print("contagem de 10 a 0:")
for i in range(10, -1, -1):
    print(i)
print("Fim!")

print("numeros pares de 0 a 100:")
for i in range(0, 101, 2):
    print(i)

print("numeros impares:")
for i in range(1, 101, 2):
    print(i)

print("digite um numero e saiba a tabuada dele")
numero = int(input("numero:"))
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")

print("soma de 1 ate N (digite o numero N e saiba a soma de 1 ate o seu numero digitado:)")
numero = int(input("number: "))
soma = 0
for i in range(1, numero + 1):
    soma += i
print(f"a soma de 1 ate {numero} é: {soma}")

print("fatorial")
numero = int(input("digite um numero para calcular o fatorial: "))
fatorial = 1
for i in range(1, numero + 1):
    fatorial *= i
print(f"o fatorial de {numero} é: {fatorial}")

print("quantidade de pares")
quantidade_pares = 0
for i in range(10):
    numero = int(input("digite um numero: "))
    if numero % 2 == 0:
        quantidade_pares += 1
print("a quantidade de numeros pares é:", quantidade_pares)

print("soma dos positivos")
soma_positivos = 0
for i in range(10):
    numero = int(input("digite um numero: "))
    if numero > 0:
        soma_positivos += numero
print("a soma dos numeros positivos é:", soma_positivos)

print("maior valor digitado")
maior_valor = None
for i in range(5):
    numero = float(input("numero:"))
    if maior_valor is None or numero > maior_valor:
        maior_valor = numero
print("o maior valor digitado é:", maior_valor)

print("menor valor digitado")
menor_valor = None
for i in range(5):
    numero = float(input("numero:"))
    if menor_valor is None or numero < menor_valor:
        menor_valor = numero
print("o menor valor digitado é:", menor_valor)

print("media de 5 notas")
soma_notas = 0
for i in range(1, 6):
    nota = float(input(f"digite a {i}ª nota:"))
    soma_notas += nota
media = soma_notas / 5
print("a media das 5 notas é:", media)

print("senha ate acertar")
senha_correta = "157911"
senha = input("senha:")
while senha != senha_correta:
    print("senha incorreta, tente novamente")
    senha = input("senha:")
print("senha correta, acesso permitido")

print("validacao de numero positivo com while")
numero = int(input("digite um numero maior que zero: "))
while numero <= 0:
    numero = int(input("valor invalido. digite outro numero maior que zero: "))
print("numero valido:", numero)

print("validacao de numero positivo com for")
from itertools import count
for tentativa in count(1):
    numero = int(input("digite um numero maior que zero: "))
    if numero > 0:
        print("numero valido:", numero)
        break
opcao = ""
while opcao != "0":
    print("\n--- MENU ---")
    print("1 - Dizer ola")
    print("2 - Mostrar uma mensagem")
    print("0 - Sair")
    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        print("Ola!")
    elif opcao == "2":
        print("Esta e uma mensagem.")
    elif opcao == "0":
        print("Saindo...")
    else:
        print("Opcao invalida. Tente novamente.")

print("\n66. soma ate zero")
soma = 0
numero = float(input("digite um numero (0 para encerrar): "))
while numero != 0:
    soma += numero
    numero = float(input("digite um numero (0 para encerrar): "))
print("a soma final e:", soma)

print("\n67. quantidade indefinida de notas")
soma_notas = 0
quantidade_notas = 0
nota = float(input("digite uma nota (-1 para encerrar): "))
while nota != -1:
    soma_notas += nota
    quantidade_notas += 1
    nota = float(input("digite uma nota (-1 para encerrar): "))
if quantidade_notas > 0:
    print("quantidade de notas validas:", quantidade_notas)
    print("media das notas:", soma_notas / quantidade_notas)
else:
    print("nenhuma nota valida foi digitada")

print("\n68. adivinhacao fixa")
numero_secreto = 37
palpite = int(input("adivinhe o numero secreto: "))
while palpite != numero_secreto:
    if palpite < numero_secreto:
        print("o numero secreto e maior")
    else:
        print("o numero secreto e menor")
    palpite = int(input("tente novamente: "))
print("voce acertou!")

print("\n69. primo")
numero = int(input("digite um numero inteiro maior que 1: "))
if numero <= 1:
    print("numero invalido")
else:
    primo = True
    for divisor in range(2, int(numero ** 0.5) + 1):
        if numero % divisor == 0:
            primo = False
            break
    if primo:
        print("o numero e primo")
    else:
        print("o numero nao e primo")

print("\n70. primos em um intervalo")
inicio = int(input("digite o primeiro numero: "))
fim = int(input("digite o segundo numero: "))
if inicio > fim:
    inicio, fim = fim, inicio
print("numeros primos no intervalo:")
for numero in range(inicio, fim + 1):
    if numero > 1:
        primo = True
        for divisor in range(2, int(numero ** 0.5) + 1):
            if numero % divisor == 0:
                primo = False
                break
        if primo:
            print(numero)

print("\n71. quantidade de caracteres")
texto = input("digite uma palavra ou frase: ")
print("quantidade de caracteres:", len(texto))

print("\n72. maiusculas e minusculas")
frase = input("digite uma frase: ")
print("em maiusculas:", frase.upper())
print("em minusculas:", frase.lower())

print("\n73. primeiro e ultimo caractere")
palavra = input("digite uma palavra: ")
if palavra:
    print("primeiro caractere:", palavra[0])
    print("ultimo caractere:", palavra[-1])
else:
    print("a palavra esta vazia.")

print("\n74. contar letras A")
frase = input("digite uma frase: ")
print("quantidade de letras A:", frase.lower().count("a"))

print("\n75. palindromo")
palavra = input("digite uma palavra: ")
if palavra.lower() == palavra.lower()[::-1]:
    print("e um palindromo.")
else:
    print("nao e um palindromo.")

print("\n76. inverter texto")
texto = input("digite uma palavra ou frase: ")
print("texto invertido:", texto[::-1])

print("\n77. separar palavras")
frase = input("digite uma frase: ")
for palavra in frase.split():
    print(palavra)

print("\n78. quantidade de palavras")
frase = input("digite uma frase: ")
print("quantidade de palavras:", len(frase.split()))

print("\n79. substituicao")
frase = input("digite uma frase: ")
palavra_antiga = input("digite a palavra a ser substituida: ")
palavra_nova = input("digite a nova palavra: ")
print("frase resultante:", frase.replace(palavra_antiga, palavra_nova))

print("\n80. email basico")
email = input("digite um endereco de email: ")
posicao_arroba = email.find("@")
if posicao_arroba != -1 and email.find(".", posicao_arroba + 1) != -1:
    print("email valido na verificacao basica.")
else:
    print("email invalido na verificacao basica.")

print("\n81. lista de nomes")
nomes = ["Ana", "Bruno", "Carla", "Diego", "Elaine"]
for nome in nomes:
    print(nome)

print("\n82. adicionar nomes")
nomes = []
for i in range(5):
    nome = input(f"digite o {i + 1}o nome: ")
    nomes.append(nome)
print("lista final:", nomes)

print("\n83. soma de uma lista")
numeros = [10, 20, 30, 40, 50]
soma = 0
for numero in numeros:
    soma += numero
print("soma da lista:", soma)

print("\n84. maior da lista")
numeros = [12, 5, 27, 18, 9]
maior = numeros[0]
for numero in numeros[1:]:
    if numero > maior:
        maior = numero
print("maior da lista:", maior)

print("\n85. menor da lista")
numeros = [12, 5, 27, 18, 9]
menor = numeros[0]
for numero in numeros[1:]:
    if numero < menor:
        menor = numero
print("menor da lista:", menor)

print("\n86. media da lista")
notas = []
for i in range(1, 6):
    notas.append(float(input(f"digite a {i}a nota: ")))
media = sum(notas) / len(notas)
print("media:", media)

print("\n87. filtrar pares")
numeros = [1, 2, 3, 4, 5, 6, 7, 8]
numeros_pares = []
for numero in numeros:
    if numero % 2 == 0:
        numeros_pares.append(numero)
print("numeros pares:", numeros_pares)

print("\n88. remover elemento")
nomes = ["Ana", "Bruno", "Carla", "Diego"]
nome = input("digite o nome a remover: ")
if nome in nomes:
    nomes.remove(nome)
    print("nome removido. lista atual:", nomes)
else:
    print("nome nao encontrado")

print("\n89. buscar elemento")
produtos = []
for i in range(5):
    produtos.append(input(f"digite o {i + 1}o produto: "))
produto = input("digite o produto a buscar: ")
if produto in produtos:
    print("produto cadastrado")
else:
    print("produto nao cadastrado")

print("\n90. ordenar numeros")
numeros = []
for i in range(6):
    numeros.append(float(input(f"digite o {i + 1}o numero: ")))
print("lista crescente:", sorted(numeros))
print("lista decrescente:", sorted(numeros, reverse=True))

print("\n91. sem repeticoes")
numeros = []
for i in range(10):
    numeros.append(int(input(f"digite o {i + 1}o numero: ")))
print("valores distintos:", set(numeros))

print("\n92. intersecao de conjuntos")
conjunto_a = {1, 2, 3, 4, 5}
conjunto_b = {4, 5, 6, 7, 8}
print("valores em ambos os conjuntos:", conjunto_a & conjunto_b)

print("\n93. tupla de coordenadas")
coordenada = (10, 25)
x, y = coordenada
print("x:", x)
print("y:", y)

print("\n94. dicionario de pessoa")
pessoa = {"nome": "Ana", "idade": 20, "cidade": "Sao Paulo"}
print(f"{pessoa['nome']} tem {pessoa['idade']} anos e mora em {pessoa['cidade']}.")

print("\n95. cadastro de aluno")
nome_aluno = input("digite o nome do aluno: ")
nota1 = float(input("digite a primeira nota: "))
nota2 = float(input("digite a segunda nota: "))
aluno = {"nome": nome_aluno, "nota1": nota1, "nota2": nota2}
aluno["media"] = (nota1 + nota2) / 2
print("dados do aluno:", aluno)

print("\n96. lista de dicionarios")
produtos = [
    {"nome": "Teclado", "preco": 120.0},
    {"nome": "Mouse", "preco": 80.0},
    {"nome": "Monitor", "preco": 950.0}
]
for produto in produtos:
    print(f"{produto['nome']}: R$ {produto['preco']:.2f}")

print("\n97. produto mais caro")
produtos = [
    {"nome": "Teclado", "preco": 120.0},
    {"nome": "Mouse", "preco": 80.0},
    {"nome": "Monitor", "preco": 950.0}
]
produto_mais_caro = produtos[0]
for produto in produtos[1:]:
    if produto["preco"] > produto_mais_caro["preco"]:
        produto_mais_caro = produto
print("produto mais caro:", produto_mais_caro["nome"])

print("\n98. agenda telefonica")
agenda = {"Ana": "1111-1111", "Bruno": "2222-2222", "Carla": "3333-3333"}
nome = input("digite o nome para buscar: ")
if nome in agenda:
    print("telefone:", agenda[nome])
else:
    print("contato nao encontrado")

print("\n99. contagem de palavras")
frase = input("digite uma frase: ")
contagem = {}
for palavra in frase.lower().split():
    if palavra in contagem:
        contagem[palavra] += 1
    else:
        contagem[palavra] = 1
print("contagem:", contagem)

print("\n100. estoque")
estoque = {"notebook": 5, "mouse": 12, "teclado": 8}
produto = input("digite o produto: ").lower()
quantidade = int(input("digite a quantidade a retirar: "))
if produto in estoque:
    if quantidade >= 0 and quantidade <= estoque[produto]:
        estoque[produto] -= quantidade
        print("retirada realizada. estoque atual:", estoque[produto])
    else:
        print("estoque insuficiente ou quantidade invalida")
else:
    print("produto nao encontrado")

print("\n101. funcao saudacao")
def saudacao():
    print("Bem-vindo ao programa!")
saudacao()

print("\n102. saudacao com nome")
def saudacao_com_nome(nome):
    print(f"Bem-vindo(a), {nome}!")
saudacao_com_nome(input("digite seu nome: "))

print("\n103. somar dois numeros")
def somar_numeros(a, b):
    return a + b
valor_soma = somar_numeros(float(input("primeiro numero: ")), float(input("segundo numero: ")))
print("soma:", valor_soma)

print("\n104. maior entre dois")
def maior_entre_dois(a, b):
    if a >= b:
        return a
    return b
print("maior:", maior_entre_dois(float(input("primeiro numero: ")), float(input("segundo numero: "))))

print("\n105. par ou impar com retorno")
def par_ou_impar(numero):
    if numero % 2 == 0:
        return "par"
    return "impar"
print(par_ou_impar(int(input("digite um numero inteiro: "))))

print("\n106. calcular media")
def calcular_media(nota1, nota2, nota3):
    return (nota1 + nota2 + nota3) / 3
print("media:", calcular_media(float(input("nota 1: ")), float(input("nota 2: ")), float(input("nota 3: "))))

print("\n107. area do retangulo em funcao")
def area_retangulo(largura, altura):
    return largura * altura
print("area:", area_retangulo(float(input("largura: ")), float(input("altura: "))))

print("\n108. conversor de Celsius")
def celsius_para_fahrenheit(celsius):
    return celsius * 9 / 5 + 32
print("fahrenheit:", celsius_para_fahrenheit(float(input("temperatura Celsius: "))))

print("\n109. fatorial em funcao")
def fatorial(numero):
    resultado = 1
    for i in range(1, numero + 1):
        resultado *= i
    return resultado
print("fatorial:", fatorial(int(input("digite um numero nao negativo: "))))

print("\n110. verificar primo")
def verificar_primo(numero):
    if numero <= 1:
        return False
    for divisor in range(2, int(numero ** 0.5) + 1):
        if numero % divisor == 0:
            return False
    return True
print(verificar_primo(int(input("digite um numero inteiro: "))))

print("\n111. contar vogais")
def contar_vogais(texto):
    vogais = "aeiouAEIOU"
    return sum(1 for caractere in texto if caractere in vogais)
print("vogais:", contar_vogais(input("digite um texto: ")))

print("\n112. maior valor de lista")
def maior_lista(valores):
    if not valores:
        return None
    maior = valores[0]
    for valor in valores[1:]:
        if valor > maior:
            maior = valor
    return maior
print("maior da lista:", maior_lista([3, 9, 2, 15, 7]))

print("\n113. media de lista")
def media_lista(valores):
    if not valores:
        return None
    soma = 0
    for valor in valores:
        soma += valor
    return soma / len(valores)
print("media da lista:", media_lista([7.5, 8.0, 6.5, 9.0]))

print("\n114. filtrar positivos")
def filtrar_positivos(valores):
    positivos = []
    for valor in valores:
        if valor > 0:
            positivos.append(valor)
    return positivos
print("positivos:", filtrar_positivos([-3, 0, 5, -1, 8]))

print("\n115. calculadora por funcoes")
def somar(a, b):
    return a + b
def subtrair(a, b):
    return a - b
def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b == 0:
        return None
    return a / b
opcao = ""
while opcao != "0":
    print("1 - Somar | 2 - Subtrair | 3 - Multiplicar | 4 - Dividir | 0 - Sair")
    opcao = input("escolha: ")
    if opcao in ("1", "2", "3", "4"):
        numero1 = float(input("primeiro numero: "))
        numero2 = float(input("segundo numero: "))
        if opcao == "1":
            print("resultado:", somar(numero1, numero2))
        elif opcao == "2":
            print("resultado:", subtrair(numero1, numero2))
        elif opcao == "3":
            print("resultado:", multiplicar(numero1, numero2))
        elif opcao == "4":
            resultado = dividir(numero1, numero2)
            print("erro: divisao por zero" if resultado is None else f"resultado: {resultado}")

print("\n116. gravar nome em arquivo")
nome = input("digite um nome: ")
with open("nomes.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(nome + "\n")

print("\n117. adicionar varios nomes")
nome = input("digite um nome (ou 'sair'): ")
with open("nomes.txt", "a", encoding="utf-8") as arquivo:
    while nome.lower() != "sair":
        arquivo.write(nome + "\n")
        nome = input("digite outro nome (ou 'sair'): ")

print("\n118. ler arquivo")
try:
    with open("nomes.txt", "r", encoding="utf-8") as arquivo:
        print(arquivo.read())
except FileNotFoundError:
    print("arquivo nomes.txt nao encontrado")

print("\n119. ler linha por linha")
try:
    with open("nomes.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            print(linha.strip())
except FileNotFoundError:
    print("arquivo nomes.txt nao encontrado")

print("\n120. contar linhas")
caminho = input("digite o caminho do arquivo de texto: ")
try:
    with open(caminho, "r", encoding="utf-8") as arquivo:
        print("quantidade de linhas:", len(arquivo.readlines()))
except FileNotFoundError:
    print("arquivo nao encontrado")

print("\n121. tratamento de numero invalido")
try:
    numero = int(input("digite um numero inteiro: "))
    print("numero valido:", numero)
except ValueError:
    print("erro: digite um numero inteiro valido")

print("\n122. divisao segura")
try:
    numero1 = float(input("primeiro numero: "))
    numero2 = float(input("segundo numero: "))
    print("resultado:", numero1 / numero2)
except ValueError:
    print("erro: entrada invalida")
except ZeroDivisionError:
    print("erro: divisao por zero")

print("\n123. modulo proprio")
import calculos
print("soma pelo modulo:", calculos.somar(10, 5))
print("subtracao pelo modulo:", calculos.subtrair(10, 5))

print("\n124. primeira classe")
class Pessoa:
    def __init__(self, nome="Ana", idade=20):
        self.nome = nome
        self.idade = idade
pessoa = Pessoa()
print(pessoa.nome)
print(pessoa.idade)

print("\n125. construtor")
pessoa1 = Pessoa("Ana", 20)
pessoa2 = Pessoa("Bruno", 35)
print(pessoa1.nome, pessoa1.idade)
print(pessoa2.nome, pessoa2.idade)

print("\n126. metodo apresentar")
def apresentar(self):
    print(f"Meu nome e {self.nome} e tenho {self.idade} anos.")
Pessoa.apresentar = apresentar
pessoa1.apresentar()

print("\n127. classe Produto")
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
produto1 = Produto("Teclado", 120.0)
produto2 = Produto("Mouse", 80.0)
produto3 = Produto("Monitor", 950.0)
for produto in (produto1, produto2, produto3):
    print(produto.nome, produto.preco)

print("\n128. metodo de desconto")
def aplicar_desconto(self, percentual):
    self.preco -= self.preco * percentual / 100
Produto.aplicar_desconto = aplicar_desconto
produto1.aplicar_desconto(10)
print("preco com desconto:", produto1.preco)

print("\n129. conta bancaria")
class ContaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
    def sacar(self, valor):
        if 0 < valor <= self.saldo:
            self.saldo -= valor
            return True
        return False
conta = ContaBancaria("Ana", 100)
conta.depositar(50)
conta.sacar(30)
print("saldo:", conta.saldo)

print("\n130-131. aluno")
class Aluno:
    def __init__(self, nome, notas):
        self.nome = nome
        self.notas = notas
    def calcular_media(self):
        if not self.notas:
            return 0
        return sum(self.notas) / len(self.notas)
    def situacao(self):
        if self.calcular_media() >= 6:
            return "Aprovado"
        return "Reprovado"
aluno = Aluno("Bruno", [7.0, 6.5, 8.0])
print("media:", aluno.calcular_media())
print("situacao:", aluno.situacao())

print("\n132. retangulo como objeto")
class Retangulo:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura
    def calcular_area(self):
        return self.largura * self.altura
    def calcular_perimetro(self):
        return 2 * (self.largura + self.altura)
retangulo = Retangulo(10, 5)
print("area:", retangulo.calcular_area())
print("perimetro:", retangulo.calcular_perimetro())

print("\n133. carro")
class Carro:
    def __init__(self, modelo, velocidade_maxima):
        self.modelo = modelo
        self.velocidade_atual = 0
        self.velocidade_maxima = velocidade_maxima
    def acelerar(self, valor):
        if valor > 0:
            self.velocidade_atual = min(self.velocidade_atual + valor, self.velocidade_maxima)
    def frear(self, valor):
        if valor > 0:
            self.velocidade_atual = max(self.velocidade_atual - valor, 0)
carro = Carro("Sedan", 200)
carro.acelerar(80)
carro.frear(30)
print("velocidade:", carro.velocidade_atual)

print("\n134. biblioteca")
class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True
class Biblioteca:
    def __init__(self):
        self.livros = []
    def adicionar(self, livro):
        self.livros.append(livro)
    def listar(self):
        for livro in self.livros:
            estado = "disponivel" if livro.disponivel else "emprestado"
            print(livro.titulo, "-", livro.autor, "-", estado)
    def emprestar(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower() and livro.disponivel:
                livro.disponivel = False
                return True
        return False
    def devolver(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower() and not livro.disponivel:
                livro.disponivel = True
                return True
        return False
biblioteca = Biblioteca()
biblioteca.adicionar(Livro("Dom Casmurro", "Machado de Assis"))
biblioteca.listar()

print("\n135. sistema final")
class SistemaProduto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
produtos_sistema = []
opcao = ""
while opcao != "0":
    print("1 - Cadastrar | 2 - Listar | 3 - Buscar | 4 - Valor total | 0 - Sair")
    opcao = input("escolha: ")
    if opcao == "1":
        produtos_sistema.append(SistemaProduto(input("nome do produto: "), float(input("preco: "))))
    elif opcao == "2":
        for produto in produtos_sistema:
            print(produto.nome, produto.preco)
    elif opcao == "3":
        nome_busca = input("nome do produto: ").lower()
        encontrado = False
        for produto in produtos_sistema:
            if produto.nome.lower() == nome_busca:
                print("produto encontrado:", produto.nome, produto.preco)
                encontrado = True
        if not encontrado:
            print("produto nao encontrado")
    elif opcao == "4":
        print("valor total:", sum(produto.preco for produto in produtos_sistema))


