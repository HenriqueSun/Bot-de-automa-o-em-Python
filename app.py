import openpyxl
from urllib.parse import quote
import webbrowser
from time import sleep
import pyautogui
import os


print("Abra o navegador e faça o login no WhatsApp Web escaneando o QR Code.")
print("Você tem 20 segundos para fazer isso...")
webbrowser.open('https://web.whatsapp.com/')
sleep(20)


try:
    workbook = openpyxl.load_workbook('clientes.xlsx')
    pagina_clientes = workbook['Sheet1']
except FileNotFoundError:
    print("ERRO: Arquivo 'clientes.xlsx' não encontrado. Verifique se o nome está correto e se ele está na mesma pasta do script.")
    exit()


for linha in pagina_clientes.iter_rows(min_row=2):
    
    nome = linha[0].value
    telefone = linha[1].value
    vencimento = linha[2].value 

   
    if nome is None or telefone is None:
        print(f"Linha ignorada: nome ou telefone não preenchido.")
        continue
    
    
    mensagem = f'Olá {nome}, esta é uma mensagem automática, por favor não responda a este número.'
    
    
    link_mensagem_whatsapp = f'https://web.whatsapp.com/send?phone={telefone}&text={quote(mensagem)}'

    try:

        webbrowser.open(link_mensagem_whatsapp)
        print(f"Abrindo conversa com: {nome} ({telefone})")
        
        sleep(10) 
        
        pyautogui.press('enter')
        print(f"Mensagem enviada para {nome}!")
        
        sleep(5) 
        
        pyautogui.hotkey('ctrl', 'w')
        print("Aba fechada.")
        
        sleep(5) 

    except Exception as e:
        
        print(f'Não foi possível enviar a mensagem para "{nome}": {e}')
        
        if not os.path.exists('logs'):
            os.makedirs('logs')
        
        with open('logs/erros.csv', 'a', newline='', encoding='utf-8') as arquivo:
            arquivo.write(f'{nome},{telefone}\n')

print("Processo finalizado!")