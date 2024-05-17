print('''Olá seja bem vindo a calculadora de IMC!
Para começar digite seu peso no campo abaixo.
Atenção a virgula para separar os kilos das gramas.
Exemplo de preenchimento: 74,75
''')

peso = input('Insira seu peso: ')

peso = peso.replace(',', '.')  # Faz a troca caso uma vírgula seja inserida
peso_replaced = float(peso)  # Realiza a conversão

print('''Muto bem!
Agora por favor digite sua altura. 
Atenção a virgula para separar metros de centimetros.
Exemplo de preenchimento: 1,75
''')

altura = input('Digite sua altura: ')

altura = altura.replace(',', '.')  # Faz a troca caso uma vírgula seja inserida
altura_replaced = float(altura)  # Realiza a conversão
imc = peso_replaced / (altura_replaced * altura_replaced)  # Calculo para chegar ao IMC
imc_formatado = round(imc, 2)  # Arredonda o valor da váriavel

if 1 <= imc_formatado <= 18.5:  # {:.2f} 2 casas decimais apenas
    print('Seu IMC é: {:.2f}. Classificação: Abaixo do peso.'.format(imc_formatado))
elif 18.5 <= imc_formatado <= 24.9:
    print('Seu IMC é: {:.2f}. Classificação: Peso normal.'.format(imc_formatado))
elif 25 <= imc_formatado <= 29.9:
    print('Seu IMC é: {:.2f}. Classificação: Sobrepeso.'.format(imc_formatado))
elif 30 <= imc_formatado <= 34.9:
    print('Seu IMC é: {:.2f}. Classificação: Obesidade Grau I.'.format(imc_formatado))
elif 35 <= imc_formatado <= 39.9:
    print('Seu IMC é: {:.2f}. Classificação: Obesidade Grau II.'.format(imc_formatado))
else:
    print('Seu IMC é: {:.2f}. Classificação: Obesidade Grau III.'.format(imc_formatado))