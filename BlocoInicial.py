# Ver. 1.4.3.9 -- {Em construção}

# Bibliotecas

import pandas as pd
import numpy as np
import io
import os
import smtplib
from google.colab import files
from email.message import EmailMessage
from pandas.errors import ParserError
from IPython.display import display
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

# Estrutura de email automático
email = "drlivesey60@gmail.com"
with open('asdad.txt') as f:
    senha = f.readlines()
senha_do_email = senha[0]
# Mensagem do email
msg = EmailMessage()
msg['Subject'] = 'E-mail automático, J.A Créditos.'
msg['From'] = 'drlivesey60@gmail.com'
msg['To'] = 'drlivesey60@gmail.com'


def enviar_email(destinatario, assunto, mensagem):
    try:
        # print("Configurando mensagem de e-mail...")
        # Configurar mensagem de e-mail
        msg = MIMEMultipart()
        msg['From'] = email
        msg['To'] = destinatario
        msg['Subject'] = assunto

        # Adicionando corpo da mensagem
        msg.attach(MIMEText(mensagem, 'plain'))

        # print("Conectando ao servidor SMTP...")
        # Autenticar e enviar e-mail
        smtp_server = "smtp.gmail.com"
        smtp_port = 587  # Porta para TLS
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Iniciar conexão TLS
        # print("Fazendo login no servidor SMTP...")
        server.login(email, senha_do_email)

        # print("Enviando mensagem de e-mail...")
        server.sendmail(email, destinatario, msg.as_string())
        server.quit()

        # print("E-mail enviado com sucesso!")

    except Exception as ex4:
        print(f"Erro ao enviar e-mail: {ex4}")


# Função para salvar o DataFrame em um arquivo
def salvar_estado(df, nome_arquivo):
    try:
        df.to_csv(nome_arquivo, index=False)
        # print("Estado do DataFrame salvo com sucesso.")
    except Exception as erro:
        print(f"Erro ao salvar estado do DataFrame: {e}")


# Função para carregar o DataFrame de um arquivo
def carregar_estado(nome_arquivo):
    try:
        df = pd.read_csv(nome_arquivo)
        # print("Estado do DataFrame carregado com sucesso.")
        return df
    except FileNotFoundError:
        print("Arquivo de estado não encontrado. Iniciando com DataFrame vazio.")
        return None


def enviar_email_com_anexo(destinatario, assunto, mensagem, caminho_do_anexo):
    try:
        # Configurar servidor SMTP
        smtp_server = "smtp.gmail.com"
        smtp_port = 587  # Porta para TLS

        # Configurar mensagem de e-mail
        msg = MIMEMultipart()
        msg["Subject"] = assunto
        msg["From"] = 'drlivesey60@gmail.com'
        msg["To"] = destinatario

        # Adicionar o corpo do e-mail
        msg.attach(MIMEText(mensagem, "plain"))

        # Ler o arquivo e anexar ao e-mail
        with open(caminho_do_anexo, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename={caminho_do_anexo}",
            )
            msg.attach(part)

        # Autenticar e enviar e-mail
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()  # Iniciar conexão TLS
            server.login(email, senha_do_email)
            server.send_message(msg)

        print("E-mail com anexo enviado com sucesso!")

    except Exception as ex4:
        print(f"Erro ao enviar e-mail com anexo: {ex4}")
# Estrutura principal


# Váriaveis
login_acesso = "usuario"
senha_acesso = "senha"
login_loop = False
bloco_loop = False
df = None
df2 = None
df_processado = None

# Inicializando uma lista para armazenar propostas aceitas
propostas_aceitas = []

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
                    file_content = uploaded[file_name]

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

                    # Ajustar configuração para exibir todas as colunas
                    pd.set_option('display.max_columns', None)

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
                            mostrar_dados = input('\nVer dados armazenados? (Sim ou Não)\n').strip().lower()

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

                if mensagem_erro:
                    print(mensagem_erro)

                    enviar_email = input(
                        'Deseja enviar um e-mail (automático) ao setor de análise de dados? (Sim ou Não)\n').strip().lower()

                    if enviar_email == "sim" or enviar_email == "s":
                        print('\nE-mail enviado.\n'
                              'Retornando ao bloco inicial.\n')

                        detailed_message = f"""
O usuário não conseguiu carregar a planilha devido ao seguinte erro:
Tipo de erro: {type(e).__name__}
Mensagem de erro: {e}

Contexto do erro:
- Funcionalidade acessada: Carregar dados do Serasa
- Ação realizada: Tentativa de carregar e ler o arquivo CSV
- Nome do arquivo: {file_name}

Por favor, verifique o erro e tome as medidas necessárias para resolver o problema.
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

                            enviar_email = input(
                                'Deseja enviar um e-mail ao setor de análise de dados? (Sim ou Não)\n').strip().lower()

                            if enviar_email == "sim" or enviar_email == "s":
                                print('\nE-mail enviado\n'
                                      'Retornando ao bloco inicial.\n')

                                detailed_message = f"""
O usuário não conseguiu carregar a planilha devido ao seguinte erro:
Tipo de erro: {type(e).__name__}
Mensagem de erro: {e}

Contexto do erro:
- Funcionalidade acessada: Carregar dados do Serasa
- Ação realizada: Tentativa de carregar e ler o arquivo CSV
- Nome do arquivo: {file_name}

Por favor, verifique o erro e tome as medidas necessárias para resolver o problema.
"""

                                msg.set_content(detailed_message)
                                with (smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp):
                                    smtp.login(email, senha_do_email)
                                    smtp.send_message(msg)
                            elif enviar_email == "não" or enviar_email == "n":
                                print('\nE-mail não enviado.\n'
                                      'Retornando ao bloco inicial.\n')
            # Fim da funcionalidade 1 (um)
            # Começo da funcionalidade 2 (dois)
            elif funcionalidade == 2:
                print('\nOpção 2 acessada.\n'
                      '>Carregar propostas de crédito<\n'
                      'Selecione o arquivo da planilha que deseja extrair os dados.\n')

                mensagem_erro2 = None
                file_name2 = None

                try:
                    uploaded2 = files.upload()
                    file_name2 = list(uploaded2.keys())[0]

                    if not file_name2.endswith(".csv"):
                        raise ValueError('\nApenas arquivos CSV são suportados.\n')

                    try:
                        df2 = pd.read_csv(io.BytesIO(uploaded2[file_name2]), delimiter=";", encoding="cp1252")

                    except UnicodeDecodeError:
                        raise ValueError('\nErro de encodificação.\n'
                                         'Apenas arquivo CSV com a encodificação ANSI (Windows-1252) é suportado.\n')

                    except ParserError as e2:
                        raise ValueError('\nErro ao analisar os dados do arquivo.\n'
                                         'Verifique se a formatação está correta.\n')

                    print('\nOs dados da planilha selecionada foram armazenados internamente.\n')

                    # Ajustar configuração para exibir todas as colunas
                    pd.set_option('display.max_columns', None)

                    mostrar_dados2 = input('Ver dados armazenados? (Sim ou Não)\n').strip().lower()

                    if mostrar_dados2 == "sim" or mostrar_dados2 == "s":
                        print('\nDados extraídos:\n')
                        display(df2)
                        print('\nRetornando ao bloco inicial.\n')
                    elif mostrar_dados2 == "não" or mostrar_dados2 == "n":
                        print('\nRetornando ao bloco inicial.\n')
                    else:
                        while mostrar_dados2 != "sim" and mostrar_dados2 != "não" and mostrar_dados2 != "s" and mostrar_dados2 != "n":
                            print('\nEntrada inválida. (Sim ou Não)\n')
                            mostrar_dados2 = input('Ver dados armazenados ? (Sim ou Não)\n').strip().lower()

                            if mostrar_dados2 == "sim" or mostrar_dados2 == "s":
                                print('\nDados extraídos:\n')
                                display(df2)
                                print('\nRetornando ao bloco inicial.\n')
                            elif mostrar_dados2 == "não" or mostrar_dados2 == "n":
                                print('\nRetornando ao bloco inicial.\n')

                except ValueError as ve2:
                    mensagem_erro2 = f"\nErro: {ve2}\n"
                    e2 = ve2

                except Exception as ex2:
                    mensagem_erro2 = f"\nErro inesperado: {ex2}\n"
                    e2 = ex2

                if mensagem_erro2:
                    print(mensagem_erro2)

                    enviar_email2 = input(
                        'Deseja enviar um e-mail (automático) ao setor de análise de dados? (Sim ou Não)\n').strip().lower()

                    if enviar_email2 == "sim" or enviar_email2 == "s":
                        print('\nE-mail enviado.\n'
                              'Retornando ao bloco inicial.\n')

                        detailed_message2 = f"""
O usuário não conseguiu carregar a planilha devido ao seguinte erro:
Tipo de erro: {type(e2).__name__}
Mensagem de erro: {e2}

Contexto do erro:
- Funcionalidade acessada: Carregar propostas de crédito
- Ação realizada: Tentativa de carregar e ler o arquivo CSV
- Nome do arquivo: {file_name2}

Por favor, verifique o erro e tome as medidass necessárias para resolver o problema.
"""

                        msg.set_content(detailed_message2)
                        with (smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp):
                            smtp.login(email, senha_do_email)
                            smtp.send_message(msg)
                    elif enviar_email2 == "não" or enviar_email2 == "n":
                        print('\nE-mail não enviado.\n'
                              'Retornando ao bloco inicial.\n')
                    else:
                        while enviar_email2 != "sim" and enviar_email2 != "não" and enviar_email2 != "s" and enviar_email2 != "n":
                            print('\nEntrada inválida. (Sim ou Não)\n')

                            enviar_email2 = input(
                                'Deseja enviar um e-mail ao setor de análise de dados? (Sim ou Não)\n').strip().lower()

                            if enviar_email2 == "sim" or enviar_email2 == "s":
                                print('\nE-mail enviado.\n'
                                      'Retornando ao bloco inicial.\n')

                                detailed_message2 = f"""
O usuário não conseguiu carregar a planilha devido ao seguinte erro:
Tipo de erro: {type(e2).__name__}
Mensagem de erro: {e2}

Contexto do erro:
- Funcionalidade acessada: Carregar propostas de crédito
- Ação realizada: Tentativa de carregar e ler o arquivo CSV
- Nome do arquivo: {file_name2}

Por favor, verifique o erro e tome as medidass necessárias para resolver o problema.
"""

                                msg.set_content(detailed_message2)
                                with (smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp):
                                    smtp.login(email, senha_do_email)
                                    smtp.send_message(msg)
                            elif enviar_email2 == "não" or enviar_email2 == "n":
                                print('\nE-mail não enviado.\n'
                                      'Retornando ao bloco inicial.\n')
            # Fim da funcionalidade 2 (dois)
            # Começo da funcionalidade 3 (três)
            elif funcionalidade == 3:
                # Verificar se existe um estado salvo do DataFrame
                nome_arquivo = "estado_df_processado.csv"
                df_processado = carregar_estado(nome_arquivo)

                print('\nOpção 3 acessada.\n'
                      '>Analisar propostas de crédito<\n')

                if df_processado is not None and df_processado.empty:
                    print('\nNão há mais propostas para analisar.\n')
                    decisao = input('\nDeseja utilizar novamente a funcionalidade? (Sim ou Não)\n').strip().lower()
                    while decisao != "sim" and decisao != "s" and decisao != "não" and decisao != "n":
                        print('\nEntrada inválida. (Sim ou Não)\n')
                        decisao = input('\nDeseja utilizar novamente a funcionalidade? (Sim ou Não)\n').strip().lower()
                    if decisao == "sim" or decisao == "s":
                        os.remove(nome_arquivo)
                        df_processado = None
                    elif decisao == "não" or decisao == "n":
                        print('\nRetornando ao bloco inicial.\n')

                if df_processado is None:

                    if df is None and df2 is None:
                        print('\nNenhuma planilha carregada nas funcionalidades anteriores.\n'
                              'Por favor, carregue os dados nas funcionalidades 1 e 2.\n')
                    elif df is None:
                        print('\nNenhum dado de Serasa carregado ainda.\n'
                              'Por favor, carregue os dados na funcionalidade 1 primeiro.\n')
                    elif df2 is None:
                        print('\nNenhum dado de propostas de crédito carregado ainda.\n'
                              'Por favor, carregue os dados na funcionalidade 2 primeiro.\n')
                    else:
                        try:
                            # Selecionar coluna "SCORE" do primeiro DataFrame
                            scores = df['SCORE']

                            # Concatenar a coluna "SCORE" com os dados do segundo DataFrame
                            df_processado = pd.concat([df2, scores], axis=1)

                            # Ajustar configuração para exibir todas as colunas
                            pd.set_option('display.max_columns', None)

                            # Adiciona a lógica de score e concatena no display
                            df_processado['CLASSIF. SCORE'] = np.where(df_processado['SCORE'] < 500, 'Baixo', 'Alto')

                            # Converter colunas de datas para datetime
                            df_processado['DT INI CONTRATO'] = pd.to_datetime(df_processado['DT INI CONTRATO'],
                                                                              dayfirst=True)
                            df_processado['DT FIM CONTRATO'] = pd.to_datetime(df_processado['DT FIM CONTRATO'],
                                                                              dayfirst=True)

                            # Calcular o número de meses entre a data inicial e a data final do contrato
                            df_processado['TEMPO A SER PAGO (MESES)'] = (df_processado['DT FIM CONTRATO'] -
                                                                         df_processado['DT INI CONTRATO']).dt.days // 30

                            # Adicionar coluna de valor das prestações
                            df_processado['VALOR PRESTAÇÃO'] = round(
                                (df_processado['VALOR SOLICITADO'] / df_processado['TEMPO A SER PAGO (MESES)']) * 1.03,
                                2)

                            # Calcular o valor total das prestações para cada linha
                            df_processado['VALOR TOTAL PRESTAÇÕES'] = round(((df_processado['VALOR EMP ATIVO'] /
                                                                              df_processado[
                                                                                  'TEMPO A SER PAGO (MESES)']) * 1.03) + (
                                                                                        (df_processado[
                                                                                             'VALOR SOLICITADO'] /
                                                                                         df_processado[
                                                                                             'TEMPO A SER PAGO (MESES)']) * 1.03),
                                                                            2)

                        except KeyError:
                            print("\nErro: A(s) planilhas carregadas não possuem as colunas necessárias para processamento de análises.\n"
                                  "Verifique se a(s) planilhas estão corretas e tente novamente.\n")
                        except Exception as ex3:
                            print(f"\nErro inesperado: {ex3}\n")

                if df_processado is not None and not df_processado.empty:
                    try:
                        # Exibir os dados linha por linha
                        while not df_processado.empty:
                            index, row = df_processado.iterrows().__next__()
                            data_nascimento = datetime.strptime(row['DATA NASCIMENTO'], '%d/%m/%Y')
                            valor_prestacao = (row['VALOR SOLICITADO'] / row['TEMPO A SER PAGO (MESES)']) * 1.03
                            valor_prestacao_total = ((row['VALOR EMP ATIVO'] / row[
                                'TEMPO A SER PAGO (MESES)']) * 1.03) + valor_prestacao
                            idade = (datetime.now() - data_nascimento).days // 365

                            # Captura os dados da proposta em uma string formatada
                            dados_proposta_str = "\n".join([f"{coluna}: {valor}" for coluna, valor in row.items()])

                            print('\nDados da proposta:\n')
                            display(row.to_frame().T)

                            proposta = input(
                                '\nAceitar ou Rejeitar a proposta? (Aceitar ou Rejeitar)\n').strip().lower()
                            while proposta != "aceitar" and proposta != "rejeitar":
                                print('\nEntrada inválida. (Aceitar ou Rejeitar)\n')
                                proposta = input(
                                    '\nAceitar ou Rejeitar a proposta? (Aceitar ou Rejeitar)\n').strip().lower()

                            controle_entrada = True

                            if proposta == "aceitar":

                                # Proposta de risco
                                if idade > 50 or row['DOENÇA PRÉ-EXIST?'] == "S":
                                    print('\nProposta de risco.\n')
                                    decisao = input(
                                        '\nEnviar para o setor de análise de riscos? (Enviar)\n').strip().lower()
                                    while decisao != "enviar":
                                        print('\nEntrada inválida. (Enviar)\n')
                                        decisao = input(
                                            '\nEnviar para o setor de análise de riscos? (Enviar)\n').strip().lower()
                                    if decisao == "enviar":
                                        print('\nEnviado ao setor de análise de riscos.\n')
                                        # Enviar e-mail para o setor de análise de riscos
                                        destinatario = "drlivesey60@gmail.com"
                                        assunto = "Proposta de Crédito Enviada para Análise de Riscos"
                                        mensagem = f"""
A proposta de crédito foi enviada para análise de riscos. Seguem os detalhes:

{dados_proposta_str} 

Por favor, analise a proposta cuidadosamente.
"""
                                        enviar_email(destinatario, assunto, mensagem)
                                        df_processado.drop(index, inplace=True)
                                        salvar_estado(df_processado, nome_arquivo)

                                # Score baixo + renda suficiente
                                elif row['SCORE'] < 500 and valor_prestacao < row['RENDA BRUTA']:
                                    print('\nProponente possuí o score classificado como baixo.\n')
                                    decisao = input('\nRejeitar a proposta? (Rejeitar)\n').strip().lower()
                                    while decisao != "rejeitar":
                                        controle_entrada = False
                                        print('\nEntrada inválida. (Rejeitar)\n')
                                        decisao = input('\nRejeitar a proposta? (Rejeitar)\n').strip().lower()
                                        if decisao == "rejeitar":
                                            print(
                                                '\nProposta rejeitada: Proponente possuí o score classificado como baixo.\n')
                                            # Enviar e-mail o corretor
                                            destinatario = "drlivesey60@gmail.com"
                                            assunto = "Proposta de Crédito rejeitada."
                                            mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): Proponente possuí o score classificado como baixo.
Por favor, analise a proposta cuidadosamente.
"""
                                            enviar_email(destinatario, assunto, mensagem)
                                            df_processado.drop(index, inplace=True)
                                            salvar_estado(df_processado, nome_arquivo)
                                    if decisao == "rejeitar" and controle_entrada:
                                        print(
                                            '\nProposta rejeitada: Proponente possuí o score classificado como baixo.\n')
                                        # Enviar e-mail o corretor
                                        destinatario = "drlivesey60@gmail.com"
                                        assunto = "Proposta de Crédito rejeitada."
                                        mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): Proponente possuí o score classificado como baixo.
Por favor, analise a proposta cuidadosamente.
"""
                                        enviar_email(destinatario, assunto, mensagem)
                                        df_processado.drop(index, inplace=True)
                                        salvar_estado(df_processado, nome_arquivo)

                                # Valor da prestação > 30% Renda + score suficiente
                                elif valor_prestacao > row['RENDA BRUTA'] and row['SCORE'] >= 500:
                                    print('\nO valor da prestação ultrapassa 30% da renda declarada.\n')
                                    decisao = input('\nRejeitar a proposta? (Rejeitar)\n').strip().lower()
                                    while decisao != "rejeitar":
                                        controle_entrada = False
                                        print('\nEntrada inválida. (Rejeitar)\n')
                                        decisao = input('\nRejeitar a proposta? (Rejeitar)\n').strip().lower()
                                        if decisao == "rejeitar":
                                            print(
                                                '\nProposta rejeitada: Valor da prestação ultrapassa 30% da renda declarada.\n')
                                            # Enviar e-mail o corretor
                                            destinatario = "drlivesey60@gmail.com"
                                            assunto = "Proposta de Crédito rejeitada."
                                            mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): Valor da prestação ultrapassa 30% da renda declarada.
Por favor, analise a proposta cuidadosamente.
"""
                                            enviar_email(destinatario, assunto, mensagem)
                                            df_processado.drop(index, inplace=True)
                                            salvar_estado(df_processado, nome_arquivo)
                                    if decisao == "rejeitar" and controle_entrada:
                                        print(
                                            '\nProposta rejeitada: Valor da prestação ultrapassa 30% da renda declarada.\n')
                                        # Enviar e-mail o corretor
                                        destinatario = "drlivesey60@gmail.com"
                                        assunto = "Proposta de Crédito rejeitada."
                                        mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): Valor da prestação ultrapassa 30% da renda declarada.
Por favor, analise a proposta cuidadosamente.
"""
                                        enviar_email(destinatario, assunto, mensagem)
                                        df_processado.drop(index, inplace=True)
                                        salvar_estado(df_processado, nome_arquivo)

                                # Valor das prestações > 30% Renda + score insuficiente
                                elif valor_prestacao_total > row['RENDA BRUTA'] and row['SCORE'] < 500:
                                    print(
                                        '\nO valor total das prestações ultrapassa 30% da renda declarada e o score é classificado como baixo.\n')
                                    decisao = input('\nRejeitar a proposta? (Rejeitar)\n').strip().lower()
                                    while decisao != "rejeitar":
                                        controle_entrada = False
                                        print('\nEntrada inválida. (Rejeitar)\n')
                                        decisao = input('\nRejeitar a proposta? (Rejeitar)\n').strip().lower()
                                        if decisao == "rejeitar":
                                            print(
                                                '\nProposta rejeitada: O valor total das prestações ultrapassa 30% da renda declarada; score classificado como baixo.\n')
                                            # Enviar e-mail o corretor
                                            destinatario = "drlivesey60@gmail.com"
                                            assunto = "Proposta de Crédito rejeitada."
                                            mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): O valor total das prestações ultrapassa 30% da renda declarada; score classificado como baixo.
Por favor, analise a proposta cuidadosamente.
"""
                                            enviar_email(destinatario, assunto, mensagem)
                                            df_processado.drop(index, inplace=True)
                                            salvar_estado(df_processado, nome_arquivo)
                                    if decisao == "rejeitar" and controle_entrada:
                                        print(
                                            '\nProposta rejeitada: O valor total das prestações ultrapassa 30% da renda declarada; score classificado como baixo.\n')
                                        # Enviar e-mail o corretor
                                        destinatario = "drlivesey60@gmail.com"
                                        assunto = "Proposta de Crédito rejeitada."
                                        mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): O valor total das prestações ultrapassa 30% da renda declarada; score classificado como baixo.
Por favor, analise a proposta cuidadosamente.
"""
                                        enviar_email(destinatario, assunto, mensagem)
                                        df_processado.drop(index, inplace=True)
                                        salvar_estado(df_processado, nome_arquivo)

                                # Valor das prestações > 30% + score suficiente
                                elif valor_prestacao_total > row['RENDA BRUTA'] and row['SCORE'] >= 500:
                                    print('\nO valor total das prestações ultrapassa 30% da renda declarada.\n')
                                    decisao = input('\nRejeitar a proposta? (Rejeitar)\n').strip().lower()
                                    while decisao != "rejeitar":
                                        controle_entrada = False
                                        print('\nEntrada inválida. (Rejeitar)\n')
                                        decisao = input('\nRejeitar a proposta? (Rejeitar)\n').strip().lower()
                                        if decisao == "rejeitar":
                                            print(
                                                '\nProposta rejeitada: O valor total das prestações ultrapassa 30% da renda declarada.\n')
                                            # Enviar e-mail o corretor
                                            destinatario = "drlivesey60@gmail.com"
                                            assunto = "Proposta de Crédito rejeitada."
                                            mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): O valor total das prestações ultrapassa 30% da renda declarada.
Por favor, analise a proposta cuidadosamente.
"""
                                            enviar_email(destinatario, assunto, mensagem)
                                            df_processado.drop(index, inplace=True)
                                            salvar_estado(df_processado, nome_arquivo)
                                    if decisao == "rejeitar" and controle_entrada:
                                        print(
                                            '\nProposta rejeitada: O valor total das prestações ultrapassa 30% da renda declarada.\n')
                                        # Enviar e-mail o corretor
                                        destinatario = "drlivesey60@gmail.com"
                                        assunto = "Proposta de Crédito rejeitada."
                                        mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): O valor total das prestações ultrapassa 30% da renda declarada.
Por favor, analise a proposta cuidadosamente.
"""
                                        enviar_email(destinatario, assunto, mensagem)
                                        df_processado.drop(index, inplace=True)
                                        salvar_estado(df_processado, nome_arquivo)

                                # Score baixo + renda insuficiente
                                elif valor_prestacao > row['RENDA BRUTA'] and row['SCORE'] < 500:
                                    print(
                                        '\nO valor da prestação ultrapassa 30% da renda declarada e o score é classificado como baixo.\n')
                                    decisao = input('\nRejeitar a proposta? (Rejeitar)\n').strip().lower()
                                    while decisao != "rejeitar":
                                        controle_entrada = False
                                        print('\nEntrada inválida. (Rejeitar)\n')
                                        decisao = input('\nRejeitar a proposta? (Rejeitar)\n').strip().lower()
                                        if decisao == "rejeitar":
                                            print(
                                                '\nProposta rejeitada: Valor da prestação ultrapassa 30% da renda declarada; score classificado como baixo.\n')
                                            # Enviar e-mail o corretor
                                            destinatario = "drlivesey60@gmail.com"
                                            assunto = "Proposta de Crédito rejeitada."
                                            mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): Valor da prestação ultrapassa 30% da renda declarada; score classificado como baixo.
Por favor, analise a proposta cuidadosamente.
"""
                                            enviar_email(destinatario, assunto, mensagem)
                                            df_processado.drop(index, inplace=True)
                                            salvar_estado(df_processado, nome_arquivo)
                                    if decisao == "rejeitar" and controle_entrada:
                                        print(
                                            '\nProposta rejeitada: Valor da prestação ultrapassa 30% da renda declarada; score classificado como baixo.\n')
                                        # Enviar e-mail o corretor
                                        destinatario = "drlivesey60@gmail.com"
                                        assunto = "Proposta de Crédito rejeitada."
                                        mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): Valor da prestação ultrapassa 30% da renda declarada; score classificado como baixo.
Por favor, analise a proposta cuidadosamente.
"""
                                        enviar_email(destinatario, assunto, mensagem)
                                        df_processado.drop(index, inplace=True)
                                        salvar_estado(df_processado, nome_arquivo)

                                else:
                                    print('\nProposta aceita.\n')
                                    # Enviar e-mail o corretor
                                    propostas_aceitas.append(row.to_dict())
                                    destinatario = "drlivesey60@gmail.com"
                                    assunto = "Proposta de Crédito aceitada."
                                    mensagem = f"""
A proposta de crédito foi aceita. Seguem os detalhes:

{dados_proposta_str} 

Por favor, analise a proposta cuidadosamente.
"""
                                    enviar_email(destinatario, assunto, mensagem)
                                    df_processado.drop(index, inplace=True)
                                    salvar_estado(df_processado, nome_arquivo)

                            elif proposta == "rejeitar":
                                motivo_concat = None
                                if idade > 50 or row['DOENÇA PRÉ-EXIST?'] == "S":
                                    print('\nProposta de risco.\n')
                                    decisao = input(
                                        '\nEnviar para o setor de análise de riscos? (Enviar)\n').strip().lower()
                                    while decisao != "enviar":
                                        print('\nEntrada inválida. (Enviar)\n')
                                        decisao = input(
                                            '\nEnviar para o setor de análise de riscos? (Enviar)\n').strip().lower()
                                        if decisao == "enviar":
                                            print('\nEnviado ao setor de análise de riscos.\n')
                                            # Enviar e-mail para o setor de análise de riscos
                                            destinatario = "drlivesey60@gmail.com"
                                            assunto = "Proposta de Crédito Enviada para Análise de Riscos"
                                            mensagem = f"""
A proposta de crédito foi enviada para análise de riscos. Seguem os detalhes:

{dados_proposta_str} 

Por favor, analise a proposta cuidadosamente.
"""
                                            enviar_email(destinatario, assunto, mensagem)
                                            df_processado.drop(index, inplace=True)
                                            salvar_estado(df_processado, nome_arquivo)
                                    if decisao == "enviar":
                                        print('\nEnviado ao setor de análise de riscos.\n')
                                        # Enviar e-mail para o setor de análise de riscos
                                        destinatario = "drlivesey60@gmail.com"
                                        assunto = "Proposta de Crédito Enviada para Análise de Riscos"
                                        mensagem = f"""
A proposta de crédito foi enviada para análise de riscos. Seguem os detalhes:

{dados_proposta_str} 

Por favor, analise a proposta cuidadosamente.
"""
                                        enviar_email(destinatario, assunto, mensagem)
                                        df_processado.drop(index, inplace=True)
                                        salvar_estado(df_processado, nome_arquivo)
                                else:
                                    print('\nProposta rejeitada.\n')
                                    if row['SCORE'] < 500 and valor_prestacao < row['RENDA BRUTA']:
                                        motivo_concat = "Proponente possuí o score classificado como baixo."
                                    elif valor_prestacao > row['RENDA BRUTA'] and row['SCORE'] >= 500:
                                        motivo_concat = "Valor da prestação ultrapassa 30% da renda declarada."
                                    elif valor_prestacao_total > row['RENDA BRUTA'] and row['SCORE'] < 500:
                                        motivo_concat = "O valor total das prestações ultrapassa 30% da renda declarada; score classificado como baixo."
                                    elif valor_prestacao_total > row['RENDA BRUTA'] and row['SCORE'] >= 500:
                                        motivo_concat = "O valor total das prestações ultrapassa 30% da renda declarada."
                                    elif valor_prestacao > row['RENDA BRUTA'] and row['SCORE'] < 500:
                                        motivo_concat = "Valor da prestação ultrapassa 30% da renda declarada; score classificado como baixo."
                                    else:
                                        motivo_concat = "Não definido."
                                    # Enviar e-mail o corretor
                                    destinatario = "drlivesey60@gmail.com"
                                    assunto = "Proposta de Crédito rejeitada."
                                    mensagem = f"""
A proposta de crédito foi rejeitada. Seguem os detalhes:

{dados_proposta_str} 

Motivo(s): {motivo_concat}
Por favor, analise a proposta cuidadosamente.
"""
                                    enviar_email(destinatario, assunto, mensagem)
                                    df_processado.drop(index, inplace=True)
                                    salvar_estado(df_processado, nome_arquivo)

                            if df_processado.empty:
                                print('\nTodas as propostas foram analisadas.\n')
                                break

                            while True:
                                continuar = input(
                                    '\nDeseja continuar analisando as próximas propostas? (Sim ou Não)\n').strip().lower()
                                if continuar == "não" or continuar == "n":
                                    print('\nRetornando ao bloco inicial.\n')
                                    break
                                elif continuar == "sim" or continuar == "s":
                                    print('\nProssiga com a análise das propostas.\n')
                                    break
                                else:
                                    print('\nEntrada inválida. (Sim ou Não)\n')
                            if continuar == "não" or continuar == "n":
                                break

                    except StopIteration:
                        print('\nTodas as propostas foram analisadas.\n')
                    except KeyError:
                        print("\nErro: A(s) planilhas carregadas não possuem as colunas necessárias para processamento de análises.\n"
                              "Verifique se a(s) planilhas estão corretas e tente novamente.\n")
                    except Exception as ex:
                        print(f"\nErro inesperado: {ex}\n")

            # Fim da funcionalidade 3 (três)
            elif funcionalidade == 4:
                print('\nOpção 4 acessada.\n'
                      '>Gerar relatório de propostas aceitas<\n')
                if propostas_aceitas:
                    print("\nGerando arquivo Excel com as propostas aceitas...\n")
                    df_aceitas = pd.DataFrame(propostas_aceitas)
                    caminho_do_arquivo = 'propostas_aceitas.xlsx'
                    df_aceitas.to_excel(caminho_do_arquivo, index=False)
                    print("\nArquivo Excel 'propostas_aceitas.xlsx' gerado com sucesso.\n")
                    # Enviar email com o relatório anexado
                    enviar_email_com_anexo("drlivesey60@gmail.com", "Relatório de Propostas Aceitas",
                                           "Segue em anexo o relatório de propostas aceitas.", caminho_do_arquivo)
                else:
                    print("\nNenhuma proposta aceita até o momento.\n")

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