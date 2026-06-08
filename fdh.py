import smtplib
import os
from email.message import EmailMessage

def carregar_dados(arquivo_txt):
    funcionarios = []
    with open(arquivo_txt, "r", encoding="utf-8") as file:
        for linha in file:
            partes = linha.strip().split(";")
            if len(partes) == 3:
                funcionarios.append({"nome": partes[0], "email": partes[1], "recibo": partes[2]})
    return funcionarios

def enviar_email(destinatario, anexo, remetente, senha):
    msg = EmailMessage()
    msg["Subject"] = "Folha de Horas " + mes + "-" + ano 
    msg["From"] = remetente
    msg["To"] = destinatario
    msg.set_content("Caro colaborador \\ Cher collaborateur, \n\nEm anexo segue a sua folha de horas de " + mes + "-" + ano + ".\n\nVeuillez trouver ci-joint votre feuille d'heures de " + mes + "-" + ano + ".")
    
    with open(anexo, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="pdf", filename=os.path.basename(anexo))
    
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(remetente, senha)
        server.send_message(msg)

def processar_envio(caminho_fdh, arquivo_txt, remetente, senha):
    funcionarios = carregar_dados(arquivo_txt)
    
    for funcionario in funcionarios:
        if funcionario["nome"] != "Nome":
            enviar_email(funcionario["email"], caminho_fdh, remetente, senha)
            print(f"Folha de Horas {mes}-{ano} enviada para {funcionario['nome']} ({funcionario['email']}).")
        else:
            print(f"Não detetado.")




# Configuracao do programa
mes = input("Digite o mês (MM): ")
ano = input("Digite o ano (AAAA): ")
    
#caminho_recibos = "P:\Geral-pCloud\\00 +Innovation\\03 Recibos de Vencimento\\" + mes + "_" + ano # Ajustar conforme necessario
caminho_fdh = "P:\\Geral-pCloud\\00 +Innovation\\06 Folha de Horas\\FDH " + mes + "-" + ano + ".pdf" # Ajustar conforme necessario
arquivo_txt = "P:\\Geral-pCloud\\00 +Innovation\\10 Automaticos\\Base.txt"  # Ajustar conforme necessario
remetente_email = "pedromagalhaes.plusinnovation@gmail.com"
senha_email = "hphi dlpe briv dksy"  # Melhor utilizar um metodo seguro para armazenar a senha

# Executar envio
processar_envio(caminho_fdh, arquivo_txt, remetente_email, senha_email)
