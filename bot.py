from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
import random

TOKEN = "7930926866:AAEslm2IZFEt9Bh7bylMMUSHxHYyaNBDjnM"

# Статистика пользователей
user_stats = {}


# Главное меню с кнопками
def get_main_menu():
    keyboard = [
        ["🎲 Рандом", "💬 Цитата", "🎰 Слоты"],
        ["🪨 Камень-ножницы-бумага", "❓ Викторина"],
        ["🔄 Перевернуть текст", "😂 Мем", "🧠 Факт"],
        ["📊 Статистика", "❓ Помощь"]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def update_stats(user_id, command):
    if user_id not in user_stats:
        user_stats[user_id] = {}
    user_stats[user_id][command] = user_stats[user_id].get(command, 0) + 1


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = f"""
Привет, {update.effective_user.first_name}! 🤖

Я LuckyBot - твой помощник для развлечений! 

Используй кнопки меню внизу ⬇️ или команды:

🎲 /random 100 - число от 1 до 100
💬 /quote - мотивирующая цитата
🔮 /8ball вопрос - магический шар
🎰 /slots - игровой автомат
🪨 /rps камень - камень-ножницы-бумага
❓ /quiz - викторина
🔄 /flip текст - перевернуть текст
😂 /meme - случайный мем
🧠 /fact - интересный факт
📊 /stats - твоя статистика
    """
    await update.message.reply_text(text, reply_markup=get_main_menu())


async def rand(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    update_stats(update.effective_user.id, 'random')

    if not context.args:
        await update.message.reply_text("Напиши число! Пример: /random 50", reply_markup=get_main_menu())
        return

    try:
        num = random.randint(1, int(context.args[0]))
        await update.message.reply_text(f"🎲 {num}", reply_markup=get_main_menu())
    except:
        await update.message.reply_text("Напиши число! Пример: /random 50", reply_markup=get_main_menu())


async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    update_stats(update.effective_user.id, 'quote')

    quotes = [
        "Начни с малого, но мечтай о большом! 💪",
        "Единственный способ сделать отличную работу - любить то, что делаешь. 🔥",
        "Не бойся ошибаться. Бойся не попробовать. 🚀",
        "Успех - это сумма маленьких усилий день за днём. ⭐",
        "Лучшее время для начала было вчера. Второе лучшее - сейчас! ⏰",
        "Ты сильнее, чем думаешь! 💎",
        "Каждый эксперт когда-то был новичком. 🌱",
        "Падать - нормально. Важно вставать каждый раз! 🦾",
        "Мечты не работают, пока не работаешь ты. 💼",
        "Будь собой. Все остальные роли заняты! 🎭",
        "Невозможно - это мнение, а не факт. 💥",
        "Всё, что ты можешь вообразить - реально. 🌟",
        "Не жди идеального момента. Создай его сам! ⚡",
        "Твоя единственная граница - это ты сам. 🏔️",
        "Маленькие шаги каждый день приводят к большим результатам. 👣",
        "Неудача - это просто возможность начать снова, но умнее. 🧠",
        "Если можешь мечтать - можешь и достичь! 🎯",
        "Сегодняшние усилия - завтрашние результаты. 📈",
        "Не останавливайся, пока не гордишься собой! 🏆",
        "Действуй так, будто невозможно проиграть. 🦁",
        "Твоё будущее создаётся тем, что ты делаешь сегодня. 🌅",
        "Великие дела состоят из маленьких действий. 🧩",
        "Верь в себя и всё станет возможным! ✨",
        "Каждый новый день - новый шанс стать лучше. 🌄",
        "Не сравнивай себя с другими. Сравнивай себя вчерашнего с собой сегодняшним. 📊",
        "Твой потенциал безграничен! 🌌",
        "Смелость - это действие несмотря на страх. 🦸",
        "Всё великое начинается с решения попробовать. 🚪",
        "Ты способен на большее, чем думаешь. 🔥",
        "Лучшая инвестиция - это инвестиция в себя. 💰"
    ]

    result = random.choice(quotes)
    await update.message.reply_text(f"💬 {result}", reply_markup=get_main_menu())


async def ball(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    update_stats(update.effective_user.id, '8ball')

    if not context.args:
        await update.message.reply_text("Задай вопрос!\nПример: /8ball стоит ли мне учиться программированию?",
                                        reply_markup=get_main_menu())
        return

    answers = [
        "✅ Да, определённо!",
        "✅ Можешь быть уверен!",
        "✅ Все знаки говорят - да!",
        "✅ Да!",
        "✅ Скорее всего да",
        "🤔 Попробуй ещё раз",
        "🤔 Спроси позже",
        "🤔 Не могу сказать сейчас",
        "🤔 Сомнительно",
        "❌ Не рассчитывай на это",
        "❌ Мой ответ - нет",
        "❌ Очень сомнительно"
    ]

    result = random.choice(answers)
    await update.message.reply_text(f"🔮 {result}", reply_markup=get_main_menu())


async def slots(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    update_stats(update.effective_user.id, 'slots')

    symbols = ["🍒", "🍋", "🍊", "🍇", "💎", "7️⃣"]

    slot1 = random.choice(symbols)
    slot2 = random.choice(symbols)
    slot3 = random.choice(symbols)

    result = f"🎰 | {slot1} | {slot2} | {slot3} |\n\n"

    if slot1 == slot2 == slot3:
        if slot1 == "💎":
            result += "💰 ДЖЕКПОТ! Три бриллианта! 🎉🎉🎉"
        elif slot1 == "7️⃣":
            result += "🎊 МЕГА ВЫИГРЫШ! Три семёрки! 🎊"
        else:
            result += "🎉 ВЫИГРЫШ! Три одинаковых!"
    elif slot1 == slot2 or slot2 == slot3 or slot1 == slot3:
        result += "😊 Почти! Два совпали!"
    else:
        result += "😔 Не повезло. Попробуй ещё!"

    await update.message.reply_text(result, reply_markup=get_main_menu())


async def rps(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    update_stats(update.effective_user.id, 'rps')

    if not context.args:
        await update.message.reply_text(
            "Выбери:\n/rps камень\n/rps ножницы\n/rps бумага",
            reply_markup=get_main_menu()
        )
        return

    user_choice = context.args[0].lower()
    choices = ["камень", "ножницы", "бумага"]

    if user_choice not in choices:
        await update.message.reply_text("Выбери: камень, ножницы или бумага", reply_markup=get_main_menu())
        return

    bot_choice = random.choice(choices)

    emoji = {"камень": "🪨", "ножницы": "✂️", "бумага": "📄"}

    result = f"Ты: {emoji[user_choice]} {user_choice}\nЯ: {emoji[bot_choice]} {bot_choice}\n\n"

    if user_choice == bot_choice:
        result += "🤝 Ничья!"
    elif (user_choice == "камень" and bot_choice == "ножницы") or \
            (user_choice == "ножницы" and bot_choice == "бумага") or \
            (user_choice == "бумага" and bot_choice == "камень"):
        result += "🎉 Ты победил!"
    else:
        result += "😔 Я победил!"

    await update.message.reply_text(result, reply_markup=get_main_menu())


async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    update_stats(update.effective_user.id, 'quiz')

    questions = [
        {
            "q": "Какая планета самая большая в Солнечной системе?",
            "answers": ["Сатурн", "Юпитер", "Нептун", "Уран"],
            "correct": 1
        },
        {
            "q": "Сколько костей в теле взрослого человека?",
            "answers": ["187", "206", "256", "300"],
            "correct": 1
        },
        {
            "q": "В каком году был основан Google?",
            "answers": ["1996", "1998", "2000", "2002"],
            "correct": 1
        },
        {
            "q": "Какой элемент обозначается символом 'Au'?",
            "answers": ["Серебро", "Алюминий", "Золото", "Медь"],
            "correct": 2
        },
        {
            "q": "Сколько струн у стандартной гитары?",
            "answers": ["4", "5", "6", "7"],
            "correct": 2
        },
        {
            "q": "Какая страна самая большая по площади?",
            "answers": ["Канада", "Китай", "США", "Россия"],
            "correct": 3
        },
        {
            "q": "Кто написал 'Гарри Поттера'?",
            "answers": ["Дж. Р. Р. Толкин", "Дж. К. Роулинг", "Стивен Кинг", "Джордж Мартин"],
            "correct": 1
        },
        {
            "q": "Сколько континентов на Земле?",
            "answers": ["5", "6", "7", "8"],
            "correct": 2
        },
        {
            "q": "Какой газ необходим для дыхания?",
            "answers": ["Азот", "Кислород", "Углекислый газ", "Водород"],
            "correct": 1
        },
        {
            "q": "Столица Японии?",
            "answers": ["Киото", "Осака", "Токио", "Нагоя"],
            "correct": 2
        },
        {
            "q": "Сколько дней в високосном году?",
            "answers": ["364", "365", "366", "367"],
            "correct": 2
        },
        {
            "q": "Какое животное самое быстрое на суше?",
            "answers": ["Лев", "Гепард", "Антилопа", "Страус"],
            "correct": 1
        },
        {
            "q": "Сколько цветов в радуге?",
            "answers": ["5", "6", "7", "8"],
            "correct": 2
        },
        {
            "q": "Какой океан самый большой?",
            "answers": ["Атлантический", "Индийский", "Северный Ледовитый", "Тихий"],
            "correct": 3
        },
        {
            "q": "Кто изобрёл телефон?",
            "answers": ["Томас Эдисон", "Александр Белл", "Никола Тесла", "Генри Форд"],
            "correct": 1
        }
    ]

    question = random.choice(questions)

    text = f"❓ {question['q']}\n\n"
    for i, answer in enumerate(question['answers'], 1):
        text += f"{i}. {answer}\n"

    text += f"\nОтветь: /answer 1 (или 2, 3, 4)"

    context.user_data['quiz_answer'] = question['correct']
    context.user_data['quiz_question'] = question['q']

    await update.message.reply_text(text, reply_markup=get_main_menu())


async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if 'quiz_answer' not in context.user_data:
        await update.message.reply_text("Сначала запусти викторину: /quiz", reply_markup=get_main_menu())
        return

    if not context.args:
        await update.message.reply_text("Напиши номер ответа! Пример: /answer 2", reply_markup=get_main_menu())
        return

    try:
        user_answer = int(context.args[0])
        correct_answer = context.user_data['quiz_answer']

        if user_answer == correct_answer:
            result = "🎉 Правильно! Молодец!"
        else:
            result = f"❌ Неправильно! Правильный ответ: {correct_answer}"

        del context.user_data['quiz_answer']
        del context.user_data['quiz_question']

        result += "\n\nСыграем ещё? /quiz"

        await update.message.reply_text(result, reply_markup=get_main_menu())
    except:
        await update.message.reply_text("Напиши номер от 1 до 4!", reply_markup=get_main_menu())


async def flip(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    update_stats(update.effective_user.id, 'flip')

    if not context.args:
        await update.message.reply_text("Напиши текст! Пример: /flip привет мир", reply_markup=get_main_menu())
        return

    text = " ".join(context.args)
    flipped = text[::-1]

    await update.message.reply_text(f"🔄 {flipped}", reply_markup=get_main_menu())


async def meme(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    update_stats(update.effective_user.id, 'meme')

    memes = [
        "Когда понял, что завтра понедельник 😱",
        "Я: буду учиться\nТакже я в 3 ночи: смотрю мемы 🤡",
        "Мозг в 23:00: спи\nМозг в 3:00: а помнишь как ты 10 лет назад... 🧠",
        "Никто:\nАбсолютно никто:\nЯ в 2 часа ночи: а что если... 🤔",
        "Когда ел, но через час снова голоден 🍕",
        "Я: сегодня буду продуктивным\nЯ через 5 минут: 📱💤",
        "Понедельник: *существует*\nЯ: это личное 😤",
        "Когда нашёл деньги в старой куртке 💰🎉",
        "Мама: иди поешь\nЯ: не хочу\n*Через 5 минут*: А что поесть? 🤔",
        "Учитель: это будет легко\nЗадание: 🔥🔥🔥",
        "Я в зеркале: 😎\nЯ на фото: 🤡",
        "Когда друг сказал смешную шутку, но ты её не понял 😅",
        "Мой мозг: не делай это\nЯ: делает\nМой мозг: я же говорил 🤦",
        "Интернет: *пропал на 1 секунду*\nЯ: что я буду делать со своей жизнью?! 😱",
        "Сон в будни: 😴\nСон в выходные: 😤 невозможно уснуть",
        "Когда притворяешься, что всё понял 😅👍",
        "Я: буду рано ложиться\nЯ в 3 ночи: смотрю 5-й сезон 📺",
        "Родители: когда я был в твоём возрасте...\nЯ: 🙄",
        "Когда получил зарплату и через день уже всё потратил 💸",
        "Новый год: *заканчивается*\nМои планы: 📉"
    ]

    result = random.choice(memes)
    await update.message.reply_text(f"😂 {result}", reply_markup=get_main_menu())


async def fact(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    update_stats(update.effective_user.id, 'fact')

    facts = [
        "🧠 Человеческий мозг генерирует около 70,000 мыслей в день",
        "🐙 Осьминоги имеют три сердца и голубую кровь",
        "🍯 Мёд никогда не портится. Археологи находили съедобный мёд в древнеегипетских гробницах",
        "⚡ Молния в 5 раз горячее, чем поверхность Солнца",
        "🦈 Акулы существуют дольше, чем деревья - более 400 миллионов лет",
        "🌍 На Земле больше звёзд на небе, чем песчинок на всех пляжах мира",
        "🧊 Горячая вода замерзает быстрее холодной (эффект Мпембы)",
        "🐌 Улитка может спать до 3 лет",
        "🎮 Первая видеоигра была создана в 1958 году - Tennis for Two",
        "🌙 На Луне нет атмосферы, поэтому следы астронавтов сохранятся миллионы лет",
        "🐝 Пчела умирает после того, как ужалит человека",
        "💎 Алмазы образуются на глубине около 150 км под землёй",
        "🦒 Жирафы спят всего 30 минут в сутки",
        "🌊 95% океана до сих пор не исследовано человеком",
        "🧬 ДНК человека на 50% совпадает с ДНК банана",
        "☄️ Каждый день на Землю падает около 100 тонн космической пыли",
        "🐘 Слоны - единственные животные, которые не умеют прыгать",
        "👁️ Глаз человека может различать около 10 миллионов цветов",
        "🌋 Самый большой вулкан в Солнечной системе находится на Марсе",
        "🦴 В теле взрослого человека 206 костей, а у младенца около 300",
        "🌳 Самому старому дереву в мире более 5000 лет",
        "🚀 Свет от Солнца до Земли доходит за 8 минут 20 секунд",
        "🐧 Пингвины могут прыгать в высоту до 2 метров",
        "📱 Первый мобильный телефон весил почти 1 килограмм",
        "🌈 Радугу можно увидеть только если Солнце находится позади тебя"
    ]

    result = random.choice(facts)
    await update.message.reply_text(f"🧠 {result}", reply_markup=get_main_menu())


async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id

    if user_id not in user_stats or not user_stats[user_id]:
        await update.message.reply_text("У тебя пока нет статистики! Используй команды бота.",
                                        reply_markup=get_main_menu())
        return

    text = f"📊 Статистика {update.effective_user.first_name}:\n\n"

    command_names = {
        'random': '🎲 Рандом',
        'quote': '💬 Цитаты',
        '8ball': '🔮 Шар',
        'slots': '🎰 Слоты',
        'rps': '🪨 Камень-ножницы-бумага',
        'quiz': '❓ Викторины',
        'flip': '🔄 Перевороты текста',
        'meme': '😂 Мемы',
        'fact': '🧠 Факты'
    }

    for command, count in sorted(user_stats[user_id].items(), key=lambda x: x[1], reverse=True):
        name = command_names.get(command, command)
        text += f"{name}: {count}\n"

    total = sum(user_stats[user_id].values())
    text += f"\n✨ Всего команд: {total}"

    await update.message.reply_text(text, reply_markup=get_main_menu())


async def text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    msg = update.message.text

    # Обработка кнопок меню
    if msg == "🎲 Рандом":
        num = random.randint(1, 100)
        await update.message.reply_text(f"🎲 {num}", reply_markup=get_main_menu())
    elif msg == "💬 Цитата":
        await quote(update, context)
    elif msg == "🎰 Слоты":
        await slots(update, context)
    elif msg == "🪨 Камень-ножницы-бумага":
        await update.message.reply_text(
            "Выбери:\n/rps камень\n/rps ножницы\n/rps бумага",
            reply_markup=get_main_menu()
        )
    elif msg == "❓ Викторина":
        await quiz(update, context)
    elif msg == "🔄 Перевернуть текст":
        await update.message.reply_text(
            "Напиши: /flip твой текст",
            reply_markup=get_main_menu()
        )
    elif msg == "😂 Мем":
        await meme(update, context)
    elif msg == "🧠 Факт":
        await fact(update, context)
    elif msg == "📊 Статистика":
        await stats(update, context)
    elif msg == "❓ Помощь":
        await start(update, context)
    elif "привет" in msg.lower() or "hello" in msg.lower() or "hi" in msg.lower():
        await update.message.reply_text(f"Привет, {update.effective_user.first_name}! 👋", reply_markup=get_main_menu())
    elif "пока" in msg.lower() or "bye" in msg.lower():
        await update.message.reply_text("Пока! Возвращайся! 👋", reply_markup=get_main_menu())
    elif "как дела" in msg.lower():
        await update.message.reply_text("Отлично! А у тебя? 😊", reply_markup=get_main_menu())
    elif "спасибо" in msg.lower() or "thanks" in msg.lower():
        await update.message.reply_text("Всегда пожалуйста! 😊", reply_markup=get_main_menu())
    else:
        await update.message.reply_text("Используй кнопки меню внизу ⬇️ или напиши /start",
                                        reply_markup=get_main_menu())


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("random", rand))
app.add_handler(CommandHandler("quote", quote))
app.add_handler(CommandHandler("8ball", ball))
app.add_handler(CommandHandler("slots", slots))
app.add_handler(CommandHandler("rps", rps))
app.add_handler(CommandHandler("quiz", quiz))
app.add_handler(CommandHandler("answer", answer))
app.add_handler(CommandHandler("flip", flip))
app.add_handler(CommandHandler("meme", meme))
app.add_handler(CommandHandler("fact", fact))
app.add_handler(CommandHandler("stats", stats))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text))

print("🤖 LuckyBot запущен и работает!")
app.run_polling()