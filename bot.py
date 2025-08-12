import time
import requests
from datetime import datetime

# ==== CONFIGURAÇÕES ====
TOKEN = "8347532046:AAGHO2pLGUJV9QCevJsQgcWZpksX1egcJ_s"  # Seu token
CHAT_ID = "-1002885054636"  # Seu Chat ID

# Mensagem fixa
mensagem = """⚡ Sinal: oportunidade encontrada

🎯 Retirada em 2x

🛑 Com apenas 1 martingale
"""

# Função para verificar se estamos dentro do horário de envio
def dentro_do_horario():
    agora = datetime.now().time()
    hora_inicio = datetime.strptime("20:00", "%H:%M").time()
    hora_fim = datetime.strptime("03:00", "%H:%M").time()

    if hora_inicio <= agora or agora <= hora_fim:
        return True
    return False

# ==== LOOP AUTOMÁTICO ====
while True:
    if dentro_do_horario():
        url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        payload = {"chat_id": CHAT_ID, "text": mensagem}
        r = requests.post(url, data=payload)

        if r.status_code == 200:
            print(f"✅ Sinal enviado às {datetime.now().strftime('%H:%M')}")
        else:
            print("❌ Erro ao enviar:", r.text)

        time.sleep(180)  # espera 3 minutos
    else:
        print(f"⏳ Fora do horário ({datetime.now().strftime('%H:%M')}). Aguardando...")
        time.sleep(60)  # verifica a cada 1 minuto se já entrou no horário