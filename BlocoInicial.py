# Ver. 1.4.3.2 -- {Em construção}

# Bibliotecas

import pandas as pd
import io
# import os
import smtplib
from google.colab import files
from email.message import EmailMessage
from pandas.errors import ParserError

# Estrutura de email automático
email = "drlivesey60@gmail.com"
with open('asdad.txt') as f:
    senha = f.readlines()
    f.close()
senha_do_email = senha[0]
# Mensagem do email
msg = EmailMessage()
msg['Subject'] = 'E-mail automático, J.A Créditos.'
msg['From'] = 'drlivesey60@gmail.com'
msg['To'] = 'drlivesey60@gmail.com'
# msg.set_content("O usuário não conseguiu carregar a planilha")

# Estrutura principal

# Váriaveis

login_acesso = "usuario"
senha_acesso = "senha"
login_loop = False
bloco_loop = False

try:
    while not login_loop:
        try:
            login = input('\nDigite aqui seu usuário.\n').strip()
            senha = input('\nDigite aqui sua senha.\n').strip()

            if login == login_acesso and senha == senha_acesso:
                print('\nBem-vindo(a) ' + login + ' ao sistema da J.A Créditos\n')
                login_loop = True
            else:
                print('\nLogin ou senha incorretos.\n')
                tentar_novamente = input('\nTentar novamente?\n').strip().lower()
                while True:
                    if tentar_novamente == "sim" or tentar_novamente == "s":
                        print('\nTente novamente.\n')
                        break
                    elif tentar_novamente == "não" or tentar_novamente == "n":
                        print('\nPrograma finalizado.\n')
                        bloco_loop = True
                        login_loop = True
                        break
                    else:
                        print('\nEntrda inválida. (Sim ou Não)\n')
                        tentar_novamente = input('\nTentar novamente? (Sim ou Não)\n').strip().lower()

        except KeyboardInterrupt:
            print('\nErro 022: Código interrompido.\n'
                  'Por favor saia do sistema e o rode novamente sem interrupções desta vez.\n')
            bloco_loop = True
            login_loop = True
            break

    while not bloco_loop:
        print('''Opções válidas para escolha:\n
1. Carregar dados do Serasa;
2. Carregar propostas de crédito;
3. Analisar propostas de crédito;
4. Gerar relatório de propostas aceitas;
5. Gerar relatório de rejeição;
6. Gerar relatório de análise de risco;
7. Encerrar o programa.\n''')
        try:
            funcionalidade = int(input('Digite o número da funcionalidade que deseja acessar. (1 à 7)\n'))

            # Começo da funcionalidade 1 (um)
            if funcionalidade == 1:
                print('\nOpção 1 acessada.\n'
                      '>Carregar dados do Serasa<\n'
                      'Selecione o arquivo da planilha que deseja extrair os dados.\n')

                mensagem_erro = None
                file_name = None

                try:
                    uploaded = files.upload()
                    file_name = list(uploaded.keys())[0]

                    if not file_name.endswith(".csv"):
                        raise ValueError('\nApenas arquivos CSV são suportados.\n')

                    try:
                        df = pd.read_csv(io.BytesIO(uploaded[file_name]), delimiter=";", encoding="cp1252")

                    except UnicodeDecodeError:
                        raise ValueError('\nErro de encodificação.\n'
                                         'Apenas arquivo CSV com a encodificação ANSI (Windows-1252) é suportado.\n')

                    except ParserError as e:
                        raise ValueError('Erro ao analisar os dados do arquivo.\n'
                                         'Verifique se a formatação está correta.\n')

                    print('\nOs dados da planilha selecionada foram armazenados internamente.\n')

                    mostrar_dados = input('Ver dados armazenados? (Sim ou Não)\n').strip().lower()

                    if mostrar_dados == "sim" or mostrar_dados == "s":
                        print('\nDados extraídos:\n')
                        display(df)
                        print('\nRetornando ao bloco inicial.\n')
                    elif mostrar_dados == "não" or mostrar_dados == "n":
                        print('\nRetornando ao bloco inicial.\n')
                    else:
                        while mostrar_dados != "sim" and mostrar_dados != "não" and mostrar_dados != "s" and mostrar_dados != "n":
                            print('\nEntrada inválida. (Sim ou Não)')
                            mostrar_dados = input('Ver dados armazenados? (Sim ou Não)\n').strip().lower()

                            if mostrar_dados == "sim" or mostrar_dados == "s":
                                print('\nDados extraídos:\n')
                                display(df)
                                print('\nRetornando ao bloco inicial.\n')
                            elif mostrar_dados == "não" or mostrar_dados == "n":
                                print('\nRetornando ao bloco inicial.\n')

                except ValueError as ve:
                    mensagem_erro = f"\nErro: {ve}\n"
                    e = ve

                except Exception as ex:
                    mensagem_erro = f"\nErro inesperado: {ex}\n"
                    e = ex
                    # print(f'\nExtração não realizada.\n'
                    #      f'{ex}')

                if mensagem_erro:
                    print(mensagem_erro)

                    enviar_email = input('Deseja enviar um e-mail (automático) ao setor de análise de dados? (Sim ou Não)\n').strip().lower()

                    if enviar_email == "sim" or enviar_email == "s":
                        print('\nE-mail enviado.\n'
                              'Retornando ao bloco inicial.\n')

                        detailed_message = f"""
O usuário não conseguiu carregar a planilha devido ao seguinte erro:
Tipo de erro: {type(e).__name__}
Mensagem de erro: {e}

Contexto do erro:
- Funcionalidade acessada: Extrair dados do Serasa
- Ação realizada: Tentativa de carregar e ler o arquivo CSV
- Nome do arquivo: {file_name}

Por favor, verifique o erro e tome as medidaas necessárias para resolver o problema.
"""

                        msg.set_content(detailed_message)
                        with (smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp):
                            smtp.login(email, senha_do_email)
                            smtp.send_message(msg)
                    elif enviar_email == "não" or enviar_email == "n":
                        print('\nE-mail não enviado.\n'
                              'Retornando ao bloco inicial.\n')
                    else:
                        while enviar_email != "sim" and enviar_email != "não" and enviar_email != "s" and enviar_email != "n":
                            print('\nEntrada inválida. (Sim ou Não)\n')

                            enviar_email = input('Deseja enviar um e-mail ao setor de análise de dados? (Sim ou Não)\n').strip().lower()

                            if enviar_email == "sim" or enviar_email == "s":
                                print('\nE-mail enviado\n'
                                      'Retornando ao bloco inicial.\n')

                                with (smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp):
                                    smtp.login(email, senha_do_email)
                                    smtp.send_message(msg)
                            elif enviar_email == "não" or enviar_email == "n":
                                print('\nE-mail não enviado.\n'
                                      'Retornando ao bloco inicial.\n')
            # Fim da funcionalidade 1 (um)

            elif funcionalidade == 2:
                print('\nOpção 2 acessada.\n'
                      '>Carregar propostas de crédito<\n'
                      'Opção indisponível no momento.\n')

            elif funcionalidade == 3:
                print('\nOpção 3 acessada.\n'
                      '>Analisar propostar de crédito<\n'
                      'Opção indisponível no momento.\n')

            elif funcionalidade == 4:
                print('\nOpção 4 acessada.\n'
                      '>Gerar relatório de propostas aceitas<\n'
                      'Opção indisponível no momento.\n')

            elif funcionalidade == 5:
                print('\nOpção 5 acessada.\n'
                      '>Gerar relatório de rejeição<\n'
                      'Opção indisponível no momento.\n')

            elif funcionalidade == 6:
                print('\nOpção 6 acessada.\n'
                      '>Gerar relatório de análise de risco<\n'
                      'Opção indisponível no momento.')

            elif funcionalidade == 7:
                print('\nOpção 7 acessada.\n'
                      '>Encerrar o programa<\n'
                      'Sistema finalizado com sucesso.\n')
                bloco_loop = True

            else:
                print('\nOpção inválida.\n'
                      'Por favor, escolha um número de 1 à 7.\n')

        except ValueError:
            print('\nErro 011: Número de funcionalidade inválido.\n'
                  'Por favor, digite somente números neste campo, não digite letras ou palavras.\n')

        except KeyboardInterrupt:
            print('\nErro 022: Código interrompido.\n'
                  'Por favor, saida do sistema e o rode novamente sem interrupções desta vez.\n')
            bloco_loop = True
            login_loop = True

except KeyboardInterrupt:
    print('\nErro 022: Código interrompido.\n'
          'Por favor saia do sistema e o rode novamente sem interrupções desta vez.\n')
    bloco_loop = True
    login_loop = True