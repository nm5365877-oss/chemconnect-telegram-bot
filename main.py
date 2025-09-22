import os
import threading
from flask import Flask
from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# اقرأ التوكن من المتغير البيئي
TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Please set the BOT_TOKEN environment variable on Render.")

# الردود الجاهزة
RESPONSES = {
    "فورم الحجز والدفع الخاص بسنه تالته": """السلام عليكم ورحمه الله وبركاته
🎓✨ ازيكم يا سنة تالتة ✨🎓

📌 فورم الحجز (سنة تالتة):
https://docs.google.com/forms/d/e/1FAIpQLSdsGSb2zuisH85edIVgW--q_ECQC9cZI99fdJ4Pukusl499ew/viewform

 الاشتراك الشهري:

الشهر الواحد: 400 ج

شهرين مع بعض: 650 ج بدل 800 ج

3 شهور مع بعض: 1000 ج بدل 1200 ج

📌 فورم دفع كل شهر:

الشهر الأول
https://forms.gle/cpQc6icjD96ccL1i6 

 الشهر التاني
https://forms.gle/BMiwSWSDGgdTMiCj6

 الشهر التالت
https://docs.google.com/forms/d/e/1FAIpQLScoQxDFccLKiueQkRtprKDK0zy98lmq3gum3TwHkf-e3OS4Xw/viewform?usp=dialog

⚠️ ملاحظات مهمة:

لو هتستفيد من عرض الخصم (شهرين أو 3 شهور):
👉 حوّل المبلغ كامل مرة واحدة.
👉 بنفس سكرين الدفع املى الفورمين (لو شهرين) أو التلاتة (لو 3 شهور).

بالتوفيق للجميع""",

    "فورم الحجز والدفع الخاص بسنه تانيه": """السلام عليكم ورحمه الله وبركاته 
ازيكم يا سنه تانيه 

📌 فورم الحجز (سنة تانيه):
https://forms.gle/s98zgR4wMrXMo5AU7

 الاشتراك الشهري:

الشهر الواحد: 250 ج

شهرين مع بعض: 400 ج بدل 500 ج

📌 فورم دفع كل شهر:

الشهر الأول
https://forms.gle/MXA3pWgTzjUdi228A

 الشهر التاني
https://docs.google.com/forms/d/e/1FAIpQLSfp5HA06EaywI7LzdACR5HGbNNl-pqp3s256KTsOVMYB0wY5A/viewform?usp=dialog

⚠️ ملاحظات مهمة:

 لو هتستفيد من عرض خصم الشهرين:
👉 حوّل المبلغ كامل مرة واحدة.
👉 بنفس سكرين الدفع املى الفورمين .

بالتوفيق للجميع""",

    "تفاصيل الكتاب وفورم الحجز": """تخيّل يكون معاك كتاب واحد بس… لكن فيه كل حاجة نفسك تلاقيها طول السنة:

* ملخص شامل جامع أهم النقاط، ومطلع لك الخلاصه من كل حاجة.
* Mind Map تخلّي المعلومات تتثبت في دماغك وتفهمك الدنيا كأنها لوحة قدامك.
* كل المعلومات الـConceptual اللي بتضيع في النص ونلف ندور عليها قبل الامتحان.
* أهم مصادر الحل اللي لازم تعدي عليها كلها عشان تكون متمكن من ال concept بشكل كامل 
* ورقة القوانين اللي بنقعد نستنى حد يجمعها عشان ناخذها منه… وهنا هتلاقيها جاهزة.
* الأسئلة النادرة اللي فكرتها مبتجيش كتير، واللي بنفضل نكتبها ونراجعها كل فترة.
* التريكات الصعبة اللي دايمًا بتحيرنا في الحل.

 بصراحة… سنة تالتة في STEM مفيش فيها حاجة أهم من دول. ده غير الوقت والمجهود الرهيب الي الكتاب ده هيوفره عليك من كتابه و تلخيص السيشنات 

 لكن كتاب الدكتور اختصر عليك المشوار كله…
مش طالب منك غير انك تستخدمه وتشتغل، وهو متكفّل بتوفير كل حاجة: ملخصك، شرحك، أسئلتك، وحلك، ومصادرك… كلهم في إيدك.

 تكلفة الكتاب:
للمشتركين في الكورس: 315 ج
لغير المشتركين: 350 ج
⚠️ (السعر لا يشمل مصاريف الشحن)

🚚 التوصيل:
خلال 10 – 14 يوم.

يومي الجمعة والسبت إجازة لشركات الشحن، لكن هنحاول نوصل في أسرع وقت.

لو هتطلب أكتر من كتاب → اكتب ملاحظة جنب الـID والعنوان بعدد الكتب.
تقدر تطلب كمجموعة مع بعض (تحطوا أكتر من ID) على عنوان واحد أو المدرسة لتقليل مصاريف الشحن.
ممكن كمان تستلم بنفسك من سنتر الحلمية → لو عايز كده، اكتب في العنوان: “استلام من سنتر الحلمية”.

📝 مهم: لازم تكتب الـID الخاص بيك وانت بتملى الفورم.

📌 فورم حجز الكتاب:
https://docs.google.com/forms/d/e/1FAIpQLScOhiD2YFSpNAM3Sti2B7GcwvtF6ECVKgLhuXj6BtxcqwS_UA/viewform?usp=header""",

    "طريقة التحميل والتسجيل على المنصة": """السلام عليكم ورحمة الله وبركاته 
الحمد لله تم الانتهاء من تحديث المنصة  
اي حد حمل المنصه قبل يوم 2/9/2025 
يحمل النسخه الجديده . 

السيشنات القديمة كلها هتترفع من جديد ولكن بجودة أعلى وبدون أي مشاكل إن شاء الله.

المطلوب من الطلبة:

1️⃣ إلغاء تثبيت النسخة القديمة من المنصة من الجهاز.
2️⃣ تحميل النسخة الجديدة من الرابط:
https://chemconnect-academy-nashaat.beta-lms.com/

3️⃣ بعد التثبيت، اعملوا Register (تسجيل) لحساب جديد.

💡 ملاحظات مهمة:
تم حل مشاكل كتير من النسخة القديمة 
من أهمها مشكلة إن المنصة كانت محتاجة نت قوي، دلوقتي بقى فيه اختيار جودة السيشن زي اليوتيوب ، يعني لو النت ضعيف ممكن تختاروا جودة أقل والسيشن هتشتغل عادي.

الرابط فيه صفحة Troubleshooting لحل المشاكل الشائعة اللي ممكن تقابلكم أثناء التنزيل، وحلولها بسيطة جدًا.

هتلاقوا كمان روابط تنزيل المنصة على:
✅ Windows
✅ Mac (Apple) بجميع أنواعه

والاكواد القديمه كلها مش هتشتغل فهتلاقوا اتبعت ليكم ع الايميل اكواد جديده للشهر الاول والتاني
اي مشكله في الاكواد برجاء التواصل مع الاسيستنت علي الرقم : 01034380045
وبالتوفيق للجميع""",

    "جروبات تالته": """السلام عليكم ورحمة الله وبركاته،

📢 حابّين نفكّركم إن جروب التليجرام مخصّص فقط لطلبة سنة تالته اللي سجّلوا من خلال فورم الحجز 

👇تقدروا تنضموا من اللينك التالي:

👩‍🎓 جروب الطلبة:
https://t.me/+noacHvMHIg41MzZk

👨‍👩‍👦 جروب أولياء الأمور:
https://chat.whatsapp.com/CoDDBypcOoQKRSqU7ntsN4""",

    "جروبات تانيه": """السلام عليكم ورحمة الله وبركاته،
 أهلاً يا تانية 

📢 حابّين نفكّركم إن جروبات الواتساب دي مخصّصة فقط لطلبة سنة تانية اللي سجّلوا من خلال فورم الحجز 

👇 تقدروا تنضموا من اللينكات التالية:

👩‍🎓 جروبات الطلبة:
https://chat.whatsapp.com/CpXCUHB4TAeKJv2UXi9tVx 
https://chat.whatsapp.com/JSLXwWBQIWSIxeBPZDseSD

👨‍👩‍👦 جروب أولياء الأمور:
https://chat.whatsapp.com/Go11D5R16fCCisV0WM5ECW""",

    "طريقة التواصل مع دكتور نشأت": """السلام عليكم ورحمة الله وبركاته 
للتواصل بخصوص أي استفسار:

👨‍⚕️ مع دكتور محمد (واتساب):
📞 01555499069

👩‍💻 مع الأسستنت (واتساب):
📞 01034380045"""
}

# دالة /start لعرض لوحة الأزرار
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["فورم الحجز والدفع الخاص بسنه تالته", "فورم الحجز والدفع الخاص بسنه تانيه"],
        ["تفاصيل الكتاب وفورم الحجز", "طريقة التحميل والتسجيل على المنصة"],
        ["جروبات تالته", "جروبات تانيه"],
        ["طريقة التواصل مع دكتور نشأت"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text("أهلاً 👋، من فضلك اختار من القائمة:", reply_markup=reply_markup)

# دالة معالجة الرسائل
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if text in RESPONSES:
        await update.message.reply_text(RESPONSES[text])
    else:
        await update.message.reply_text("من فضلك اختار سؤال من القائمة 📝")

# ---- Flask keepalive ----
flask_app = Flask("keepalive")

@flask_app.route("/")
def home():
    return "Bot is running ✅"

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    flask_app.run(host="0.0.0.0", port=port)

# ---- تشغيل البوت ----
def main():
    # شغّل الويب سيرفر في Thread منفصل
    t = threading.Thread(target=run_flask)
    t.start()

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 البوت شغال...")
    app.run_polling()

if __name__ == "__main__":
    main()
