
import logging
from telegram import Update, Bot
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from telegram.error import Forbidden

# Configura il logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

logger = logging.getLogger(__name__)

# Dettagli del bot e del gruppo
TOKEN = '8529856959:AAFA6xjpyx-3DXxaaf8hbq_mTKMBs2Ov5sQ'
GROUP_CHAT_ID = -1002635717668  # Assicurati che sia un intero
EBOOK_PATH = 'EBOOKKATANGA.pdf'

async def welcome_new_members(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Gestisce i nuovi membri che entrano nel gruppo."""
    for member in update.message.new_chat_members:
        if member.is_bot:
            continue  # Ignora i bot che entrano nel gruppo

        user_id = member.id
        first_name = member.first_name
        username = member.username

        logger.info(f"Nuovo membro rilevato: {first_name} (ID: {user_id})")

        # Messaggio di benvenuto generico per il gruppo
        welcome_message_group = (
            f"Benvenuto nel gruppo Katanga Consulting | Mbecom Srl, @{username if username else first_name}! Se sei già qui, noi per ringraziarti ti diamo l\'unico eBook che trovi in italiano dove si parla di Amazon Wholesale (vendi prodotti di marca senza investire in pubblicità). Buona lettura!"
        )

        try:
            # Invia l'eBook direttamente nel gruppo
            await context.bot.send_document(chat_id=GROUP_CHAT_ID, document=open(EBOOK_PATH, 'rb'), caption=welcome_message_group)
            logger.info(f"EBook inviato nel gruppo per {first_name} (ID: {user_id})")
        except Exception as e:
            logger.error(f"Errore durante l'invio dell'eBook nel gruppo per {first_name} (ID: {user_id}): {e}")           # In caso di errore, si potrebbe voler notificare un amministratore o loggare l'errore

def main() -> None:
    """Avvia il bot."""
    application = Application.builder().token(TOKEN).build()

    # Aggiungi un handler per i nuovi membri
    application.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome_new_members))

    # Avvia il polling
    logger.info("Bot avviato e in ascolto...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
