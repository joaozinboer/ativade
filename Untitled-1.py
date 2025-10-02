nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

# Calcula a média
media = (nota1 + nota2) / 2

# Exibe a média e verifica se o aluno foi aprovado ou reprovado
if media >= 7.0:
    print(f"Aprovado! Sua média foi {media:.2f}")
else:
    print(f"Reprovado! Sua média foi {media:.2f}")