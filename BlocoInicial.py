# Ver. 1.4.3 -- {Em construção} -- Está sendo enviada ao github em formato de testes
import pandas as pd
import io
import os
import smtplib
from google.colab import files
from email.message import EmailMessage

# Estrutura de email automatico
email = "drlivesey60@gmail.com"

with open('asdad.txt') as f:
    senha = f.readlines()

    f.close()

senha_do_email = senha[0]

msg = EmailMessage()
msg['Subject'] = 'E-mail automático, J.A Créditos.'
msg['From'] = 'drlivesey60@gmail.com'
msg['To'] = 'drlivesey60@gmail.com'
msg.set_content("O usuário não conseguiu carregar a planilha.")

# Estrutura principal
loginacesso = "usuario"
senhaacesso = "senha"

loginloop = False  # Inicializamos loginloop como False para iniciar o loop de login
blocoloop = False  # Inicializamos blocoloop como False para iniciar o loop das funcionalidades
anti_infinito = False

try:
    while not loginloop:  # Continua pedindo login até que loginloop seja True
        try:
            login = input("Digite aqui seu usuário.\n")
            senha = input("Digite aqui sua senha.\n")

            if login == loginacesso and senha == senhaacesso:
                print("\nBem-vindo(a) " + login + " ao sistema da J.A. Créditos.\n")
                loginloop = True
            else:
                print("\nLogin ou senha incorretos.\n")
                tentarnovamente = input("Tentar novamente? (Sim ou Não)\n")
                while True:
                    if tentarnovamente == "sim" or tentarnovamente == "s" or tentarnovamente == "Sim":
                        print("Tente novamente.")
                        break
                    elif tentarnovamente == "não" or tentarnovamente == "n" or tentarnovamente == "Não":
                        print("Programa finalizado.")
                        blocoloop = True
                        loginloop = True
                        break  # Encerra o loop de login se o usuário decidir não tentar novamente
                    else:
                        print("Entrada inválida. (Sim ou Não)")
                        tentarnovamente = input("Tentar novamente? (Sim ou Não)\n")

        except KeyboardInterrupt:
            print('''Erro 022: Codigo Interrompido.
Por favor saia do sistema e o rode novamente sem interrupções desta vez.''')
            break

    while not blocoloop:  # Loop para as funcionalidades do sistema
        print('''Opções válidas para escolha:\n
1. Carregar dados do Serasa;
2. Carregar propostas de crédito;
3. Analisar propostas de crédito;
4. Gerar relatório de propostas aceitas;
5. Gerar relatório de rejeição;
6. Gerar relatório de análise de risco;
7. Encerrar o programa;
''')
                try:
                    funcionalidades = int(input("Digite o número da funcionalidade que deseja acessar. (1 à 7)\n"))
                    # comeco funcionalidade 1
                    if funcionalidades == 1:
                        print("\nOpção 1 acessada >Extrair dados do Serasa<\n")
                        print("Selecione o arquivo da planilha que deseja extrair os dados.\n")

                        try:
                            uploaded = files.upload()
                            file_name = list(uploaded.keys())[0]
                            if not file_name.endswith(".csv"):
                                raise ValueError("Apenas arquivos CSV são suportados.")
                            try:
                                df = pd.read_csv(io.BytesIO(uploaded[file_name]), delimiter=';', encoding='cp1252')
                            except UnicodeDecodeError:
                                raise ValueError("Erro de codificação: Apenas arquivo CSV com a codificação ANSI (Windows-1252) é suportado.")
                            except ParserError as e:
                                raise ValueError("Erro ao analisar os dados do arquivo. Verifique a formatação.")
                            print("\nOs dados da planilha selecionada foram armazenados internamente.\n")

                            mostrardados = input("Ver dados armazenados? (Sim ou Não)\n")
                            while True:
                                if mostrardados == "sim" or mostrardados == "s" or mostrardados == "Sim":
                                    print("\nDados extraídos:\n")
                                    display(df)
                                    print("\nRetornando ao bloco inicial.\n")
                                    break
                                elif mostrardados == "não" or mostrardados == "n" or mostrardados == "Não":
                                    print("\nRetornando ao bloco inicial.\n")
                                    break
                                else:
                                    print("Entrada inválida. (Sim ou Não)")
                                    break

                        except Exception as e:
                            print(f"\nExtração não realizada.\nFalha na extração de dados do arquivo carregado: {e}\n")
                            while True:
                                enviar_email = input('Deseja enviar um e-mail ao setor de análise de dados? (Sim ou Não)\n')
                                if enviar_email == "S" or enviar_email == "s" or enviar_email == "Sim" or enviar_email == "sim":
                                    print("\nE-mail enviado.\nRetornando ao bloco inicial.\n")
                                    with (smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp):
                                        smtp.login(email, senha_do_email)
                                        smtp.send_message(msg)
                                        break
                                elif enviar_email == "N" or enviar_email == "n" or enviar_email == "Não" or enviar_email == "não":
                                    print("\nE-mail não enviado.\nRetornando ao bloco inicial.\n")
                                    break
                                else:
                                    print("\nEntrada inválida. (Sim ou Não)")
                                    break

                    # fim funcionalidade 1

                    elif funcionalidades == 2:
                        print("\nOpção 2 acessada.\nInfelizmente a opção selecionada não está funcionando no momento.\n")

                    elif funcionalidades == 3:
                        print("\nOpção 3 acessada.\nInfelizmente a opção selecionada não está funcionando no momento.\n")

                    elif funcionalidades == 4:
                        print("\nOpção 4 acessada.\nInfelizmente a opção selecionada não está funcionando no momento.\n")

                    elif funcionalidades == 5:
                        print("\nOpção 5 acessada.\nInfelizmente a opção selecionada não está funcionando no momento.\n")

                    elif funcionalidades == 6:
                        print("\nOpção 6 acessada.\nInfelizmente a opção selecionada não está funcionando no momento.\n")

                    elif funcionalidades == 7:
                        print("\nSistema finalizado com sucesso.")
                        blocoloop = True  # Encerra o loop das funcionalidades

                    else:
                        print("Opção inválida. Por favor, escolha um número de 1 a 7.")

                except ValueError:
                    print('''Erro 011: Número de funcionalidade Inválido.
Por favor digite somente números neste campo, não digite letras ou palavras.''')
                except KeyboardInterrupt:
                    print('''Erro 022: Codigo Interrompido.
Por favor saia do sistema e o rode novamente sem interrupções desta vez.''')
                    blocoloop = True

except KeyboardInterrupt:
    print('''Erro 022: Codigo Interrompido.
Por favor saia do sistema e o rode novamente sem interrupções desta vez.''')