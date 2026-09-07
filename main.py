import os
from flask import Flask
from threading import Thread
import telebot
from telebot import types

TOKEN = "8759266818:AAHO_lgVAjXrlMPUr_gt40s_2B_sE5konek"
bot = telebot.TeleBot(TOKEN)

# خادم Flask لإبقاء البوت مستيقظاً على Render 24/7
app = Flask('')

@app.route('/')
def home():
    return "Deldexa Support Bot is active and running 24/7!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# نصوص الترجمة للغات الـ 14
TEXTS = {
    'en': {
        'select_lang': "Please select your language: 🌐",
        'prompt': "Welcome to **Deldexa** Support. Please send your issue, question, or inquiry, and our team will get back to you shortly! 🌟",
        'back': "🔙 Change Language"
    },
    'fr': {
        'select_lang': "Veuillez sélectionner votre langue : 🌐",
        'prompt': "Bienvenue au support de **Deldexa**. Veuillez envoyer votre problème ou question, et notre équipe vous répondra sous peu ! 🌟",
        'back': "🔙 Changer de langue"
    },
    'es': {
        'select_lang': "Por favor, seleccione su idioma: 🌐",
        'prompt': "Bienvenido al soporte de **Deldexa**. Por favor, envíe su problema o consulta, ¡y nuestro equipo le responderá en breve! 🌟",
        'back': "🔙 Cambiar idioma"
    },
    'ar': {
        'select_lang': "الرجاء اختيار لغتك: 🌐",
        'prompt': "مرحباً بك في دعم **Deldexa**. يرجى إرسال مشكلتك أو استفسارك وسيرد عليك فريقنا في أقرب وقت! 🌟",
        'back': "🔙 تغيير اللغة"
    },
    'de': {
        'select_lang': "Bitte wählen Sie Ihre Sprache: 🌐",
        'prompt': "Willkommen beim **Deldexa** Support. Bitte senden Sie Ihr Anliegen, unser Team wird sich in Kürze bei Ihnen melden! 🌟",
        'back': "🔙 Sprache ändern"
    },
    'nl': {
        'select_lang': "Selecteer alstublieft uw taal: 🌐",
        'prompt': "Welkom bij **Deldexa** Support. Stuur alstublieft uw vraag of probleem, ons team reageert snel! 🌟",
        'back': "🔙 Taal wijzigen"
    },
    'pt': {
        'select_lang': "Por favor, selecione seu idioma: 🌐",
        'prompt': "Bem-vindo ao suporte da **Deldexa**. Por favor, envie sua dúvida ou problema, nossa equipe responderá em breve! 🌟",
        'back': "🔙 Alterar idioma"
    },
    'ru': {
        'select_lang': "Пожалуйста, выберите язык: 🌐",
        'prompt': "Добро пожаловать в службу поддержки **Deldexa**. Пожалуйста, отправьте ваш вопрос, и наша команда скоро ответит! 🌟",
        'back': "🔙 Сменить язык"
    },
    'ca': {
        'select_lang': "Si us plau, seleccioneu el vostre idioma: 🌐",
        'prompt': "Benvingut al suport de **Deldexa**. Si us plau, envieu el vostre problema o consulta i us respondrem aviat! 🌟",
        'back': "🔙 Canviar idioma"
    },
    'it': {
        'select_lang': "Seleziona la tua lingua: 🌐",
        'prompt': "Benvenuto nel supporto di **Deldexa**. Invia il tuo problema o la tua richiesta e ti risponderemo al più presto! 🌟",
        'back': "🔙 Cambia lingua"
    },
    'tr': {
        'select_lang': "Lütfen dilinizi seçin: 🌐",
        'prompt': "Deldexa Destek'e hoş geldiniz. Lütfen sorununuzu veya talebinizi gönderin, ekibimiz en kısa sürede dönüş yapacaktır! 🌟",
        'back': "🔙 Dili Değiştir"
    },
    'pl': {
        'select_lang': "Wybierz swój język: 🌐",
        'prompt': "Witaj w wsparciu **Deldexa**. Wyślij nam swój problem lub pytanie, a nasz zespół wkrótce odpowie! 🌟",
        'back': "🔙 Zmień język"
    },
    'cs': {
        'select_lang': "Vyberte prosím svůj jazyk: 🌐",
        'prompt': "Vítejte v podpoře **Deldexa**. Pošlete nám svůj problém nebo dotaz a náš tým vám brzy odpoví! 🌟",
        'back': "🔙 Změnit jazyk"
    },
    'ro': {
        'select_lang': "Vă rugăm să selectați limba: 🌐",
        'prompt': "Bun venit la suportul **Deldexa**. Vă rugăm să trimiteți problema dvs. și vă vom răspunde în curând! 🌟",
        'back': "🔙 Schimbă limba"
    }
}

# دالة إنشاء أزرار اللغات الـ 14 تماماً مثل الصورة المطلوبة
def get_language_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("English 🇬🇧", callback_data="lang_en"),
        types.InlineKeyboardButton("French 🇫🇷", callback_data="lang_fr"),
        types.InlineKeyboardButton("Spanish 🇪🇸", callback_data="lang_es"),
        types.InlineKeyboardButton("Arabic 🇸🇦", callback_data="lang_ar"),
        types.InlineKeyboardButton("German 🇩🇪", callback_data="lang_de"),
        types.InlineKeyboardButton("Dutch 🇳🇱", callback_data="lang_nl"),
        types.InlineKeyboardButton("Portuguese 🇵🇹", callback_data="lang_pt"),
        types.InlineKeyboardButton("Russian 🇷🇺", callback_data="lang_ru"),
        types.InlineKeyboardButton("Catalan 🇪🇸", callback_data="lang_ca"),
        types.InlineKeyboardButton("Italian 🇮🇹", callback_data="lang_it"),
        types.InlineKeyboardButton("Turkish 🇹🇷", callback_data="lang_tr"),
        types.InlineKeyboardButton("Polish 🇵🇱", callback_data="lang_pl"),
        types.InlineKeyboardButton("Czech 🇨🇿", callback_data="lang_cs"),
        types.InlineKeyboardButton("Romanian 🇷🇴", callback_data="lang_ro")
    )
    return markup

# عند إرسال /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        TEXTS['en']['select_lang'],
        reply_markup=get_language_keyboard()
    )

# التفاعل مع الأزرار وتغيير اللغة أو الرجوع
@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    data = call.data
    chat_id = call.message.chat.id
    message_id = call.message.message_id

    if data.startswith("lang_"):
        lang = data.split("_")[1]
        back_markup = types.InlineKeyboardMarkup()
        back_markup.add(types.InlineKeyboardButton(TEXTS[lang]['back'], callback_data="change_lang"))
        
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text=TEXTS[lang]['prompt'],
            parse_mode="Markdown",
            reply_markup=back_markup
        )
    elif data == "change_lang":
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text=TEXTS['en']['select_lang'],
            reply_markup=get_language_keyboard()
        )

if __name__ == '__main__':
    keep_alive()
    bot.infinity_polling()
