#questao1
numero = int(input("Digite o seu numero: "))
if numero >= 0:
    print("Numero positivo ou zero")
else:
    print("Numero negativo")

#questao2
senha = (input("Digite sua senha: "))
if senha == "1234":
    print("Acesso permito")
else:
    print("Acesso negado")

#questao3
numero = int(input('Digite um numero: '))
if numero % 2 == 0:  #você pode usar o operador de módulo (%). Se um número for divisível por 2 sem deixar resto, ele é par.
    print(f"O {numero} é par")
else:
    print(f"o {numero} é impar")

#questao 4
nota = int(input("Digite sua nota (de 0 a 10): "))
if nota >= 6:
    print("Aprovado.")
else:
    print(f" sua nota é {nota}, você esta reprovado.")