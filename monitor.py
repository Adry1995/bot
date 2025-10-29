import requests
import hashlib
import time
import telegram

# ======================
# CONFIGURAZIONE
# ======================

# Inserisci qui i due URL da monitorare
URLS = {
    "InPA": "https://www.inpa.gov.it/bandi-e-avvisi/dettaglio-bando-avviso/?concorso_id=00d481e19c8549ffae13ef2add3a47df",
    "Ministero Difesa": "https://www.difesa.it/amministrazione-trasparente/persociv/concorsi/ministero-della-difesa-concorsi-pubblici-per-reclutamento-di-n-1100-unita-di-personale-non-dirigenziale/55063.html"
}

BOT_TOKEN = "8400051908:AAF6Hzb5vmhIWan67TROwlnzxCKLNFXkm9s"  # <-- sostituisci con il tuo token
CHAT_ID = -1003086697822  # <-- sostituisci con l'ID del gruppo
CHECK_INTERVAL = 60  # intervallo di controllo in secondi (es. 60 = 1 minuto)

bot = telegram.Bot(token=BOT_TOKEN)

# ======================
# FUNZIONI
# ======================

def get_page_hash(url):
    """Scarica la pagina e restituisce l'hash SHA256 del contenuto"""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        content = response.text.encode('utf-8')
        return hashlib.sha256(content).hexdigest()
    except Exception as e:
        print(f"Errore nel download di {url}: {e}")
        return None

def send_notification(name, url):
    """Invia una notifica Telegram"""
    text = f"🔔 Il sito {name} è cambiato!\n👉 {url}"
    bot.send_message(chat_id=CHAT_ID, text=text, parse_mode="Markdown")

# ======================
# MONITORAGGIO
# ======================

if _name_ == "_main_":
    print("Inizio monitoraggio dei siti...")
    old_hashes = {}

    # Calcola hash iniziali
    for name, url in URLS.items():
        old_hashes[name] = get_page_hash(url)
        print(f"Hash iniziale per {name}: {old_hashes[name]}")

    while True:
        time.sleep(CHECK_INTERVAL)
        for name, url in URLS.items():
            new_hash = get_page_hash(url)
            if new_hash and old_hashes[name] and new_hash != old_hashes[name]:
                print(f"[!] Cambiamento rilevato su {name}")
                send_notification(name, url)
                old_hashes[name] = new_hash