Configuration telebot
import google.generativeai as genai

# Configuration
TELEGRAM_TOKEN = "8673803138:AAEYjvCCGoAIxITNn0B-n7am7A6drmzoMrI"
GEMINI_API_KEY = "AQ.Ab8RN6J0JfGoR7ZQQgTO5_7_7I76Y62PI3uqCJapNTT3tiHaQw"

genai.configure(api_key=GEMINI_API_KEY)

# Model နာမည်ကို models/ ခံပြီး ခေါ်ကြည့်မယ်
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="မင်းနာမည်က Oakbot ဖြစ်ပါတယ်။ မြန်မာလိုပဲ ပြန်ဖြေပေးပါ။"
)

bot = telebot.TeleBot(TELEGRAM_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Oakbot အသင့်ရှိနေပါပြီ! /Oakoak [မေးခွန်း] လို့ ရိုက်မေးနိုင်ပါတယ်။")

@bot.message_handler(commands=['Oakoak'])
def handle_oakbot(message):
    user_input = message.text.replace('/Oakoak', '').strip()
    
    if not user_input:
        bot.reply_to(message, "ဘာသိချင်သလဲ ရေးပေးပါဦး။")
        return

    if "ငါ့ကိုချစ်လား" in user_input:
        bot.reply_to(message, "ကျွန်တော်က အုပ်အုပ်လုပ်ထားတဲ့ Ai bot မလို့ ခံစားချက်မရှိပါဘူး။😄 ပိုင်ရှင်ကတော့စမ်းစမ်းဆိုတဲ့ကောင်မလေးကိုချစ်တယ်လို့ပြောဖူးပါတယ်😄")
        return

    try:
        response = model.generate_content(user_input)
        bot.reply_to(message, response.text)
    except Exception as e:
        print(f"Error: {e}")
        bot.reply_to(message, "AI နဲ့ ချိတ်ဆက်လို့မရဖြစ်နေပါတယ်။ ခဏနေမှ ပြန်စမ်းပါ။")

print("Oakbot is now running on VS Code!")
bot.polling(none_stop=True)
