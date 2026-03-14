import telebot 
import requests
from telebot import types
from bs4 import BeautifulSoup
from config import *
import sqlite3
import random


bot = telebot.TeleBot(TOKEN)

# connection = sqlite3.connect("database.db")
# cursor = connection.cursor()
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS authors (
#               id INTEGER PRIMARY KEY AUTOINCREMENT,
#               answer INTEGER,
#               correct answers INTEGER
#             )
# """)  

# connection = sqlite3.connect("database2.db")
# cursor = connection.cursor()
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS answers (
#               id INTEGER PRIMARY KEY AUTOINCREMENT,
#               answer TEXT,
#               correct_answers TEXT
#             )
# """)  

# conn = sqlite3.connect(answers, timeout=7)



connection = sqlite3.connect("database3.db")
cursor = connection.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS answers (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              answer TEXT,
              correct_answers TEXT
            )
""")  
conn = sqlite3.connect(":memory:", check_same_thread=False)



math_problems = {
    "1 + 1": 2,
    "2 + 3": 5,
    "5 - 2": 3,
    "10 - 4": 6,
    "3 * 4": 12,
    "6 / 2": 3.0,
    "9 + 8": 17,
    "15 - 7": 8,
    "7 * 3": 21,
    "20 / 5": 4.0,
    "8 + 6": 14,
    "14 - 9": 5,
    "4 * 7": 28,
    "81 / 9": 9.0,
    "12 + 15": 27,
    "30 - 12": 18,
    "6 * 6": 36,
    "48 / 8": 6.0,
    "7 + 8": 15,
    "25 - 10": 15,
    "9 * 5": 45,
    "100 / 20": 5.0,
    "11 + 13": 24,
    "50 - 25": 25,
    "8 * 9": 72,
    "64 / 8": 8.0,
    "3 + 14": 17,
    "20 - 13": 7,
    "7 * 5": 35,
    "81 / 3": 27.0,
    "5 + 17": 22,
    "22 - 11": 11,
    "6 * 7": 42,
    "90 / 3": 30.0,
    "13 + 6": 19,
    "18 - 9": 9,
    "4 * 9": 36,
    "72 / 8": 9.0,
    "10 + 25": 35,
    "40 - 15": 25,
    "5 * 8": 40,
    "144 / 12": 12.0,
    "9 + 16": 25,
    "30 - 10": 20,
    "7 * 6": 42,
    "63 / 9": 7.0,
    "12 + 8": 20,
    "50 - 20": 30,
    "3 * 15": 45,
    "100 / 4": 25.0
}
z = random.choice(list(math_problems.keys()))
x = math_problems.setdefault(z)




numbers = list(range(1, 101))



physics_calculations = {
    "На каком расстоянии от начальной точки окажется тело, если оно двигается с постоянной скоростью 5 м/с за 20 секунд?": 100,
    "Какова скорость тела, прошедшего 150 метров за 30 секунд?": 5,
    "Какой вес имеет тело массой 10 кг?": 98,
    "Вычислите работу, совершенную силой 20 Н при перемещении на 3 метра.": 60,
    "Какова сила, действующая на тело массой 5 кг, если оно приобретает ускорение 2 м/с^2?": 10,
    "Какой результат при вычислении энергии, если тело массой 2 кг использует 50 кДж энергии?": 50000,
    "Если тело движется и за 4 секунды его скорость изменилась с 0 до 8 м/с, каково его ускорение?": 2,
    "Как определить давление, если сила 200 Н действует на площадь 2 м²?": 100,
    "Масса тела равна 15 кг. Какой его вес на Земле?": 147,
    "Если температура в нагревателе повысилась на 30°C, что это значит?": "повышение температуры на 30°C",
    "Как найти энергию, если известен тепловой поток 500 Дж?": 500,
    "В какой момент времени тело прошло 100 метров, если его скорость 5 м/с?": 20,
    "Если сила сопротивления движению равна 12 Н, и перемещение происходит на 4 метра, какая работа совершена движением?": 48,
    "Какое сопротивление имеет проводник, если при напряжении 12 В по нему течет ток 3 А?": 4,
    "Какая длина кабеля необходима, чтобы при сопротивлении 5 Ом и токе 2 А падение напряжения было 10 В?": 2.5,
    "Сколько тепла нужно для нагрева 1 литра воды на 10°C, если теплоемкость 4,2 кДж/кг°C?": 42,
    "Сколько времени потребуется для зарядки батареи емкостью 2000 мАч при силе тока 1 А?": 2,
    "Если магнитный поток через катушку составляет 0.5 Вб и магнитный поток меняется за 0.1 секунд, какая сила индукции?": 5,
    "Какой магнитный момент при силе 10 Н, приложенной на плечо 0.2 м?": 2,
    "При нагревании тела на 50°C, его внутренняя энергия увеличилась на 2100 Дж. Какая теплоемкость?": 42,
    "Если плотность металла 7.8 г/см³ и объем 10 см³, какая его масса?": 78,
    "На каком расстоянии от центра шара с радиусом 10 см и плотностью ρ происходит равномерное давление 2000 Па?": 1,
    "Если у вас есть ток 3 А и сопротивление 4 Ом, какое напряжение?": 12,
    "Какова длина волны при скорости 3×10^8 м/с и частоте 10^14 Гц?": 3*10^-6,
    "Если энергия фотона с длиной волны 500 нм составляет 4×10^-19 Дж, какая частота у этого фотона?": 6*10^14,
}

random_number = random.randint(0, 1000000)


y = random.choice(list(physics_calculations.keys()))
u = physics_calculations.setdefault(y)

# algebra_url = 'https://math-oge.sdamgia.ru/test?category_id=133&filter=all'

# def get_algebra(url):
#     req = requests.get(url)
#     if req.status_code == 200:
#         soup = BeautifulSoup(req.text, 'html.parser')
#         algebra = soup.find('div', class_= 'probtext')
#         return algebra.text
# get_algebra(algebra_url)








@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, f"Привет ! пропиши /help чтобы узнать кто я.\n", parse_mode="Markdown")

@bot.message_handler(commands=['help'])
def help(message):
    bot.send_message(message.chat.id, "Я бот-шпаргалка.\n Я умею показывать формулы, утверждения по разным предметам.\nТакже я могу давать маленькие задачки для повторения. Пропиши /link", parse_mode="Markdown")


@bot.message_handler(commands=['get_notes'])
def get_notes(message):


    connection_db = sqlite3.connect("database3.db")
    cursor = connection_db.cursor()
    
    bot.send_message(message.chat.id, f"{cursor.fetchall()}")


    connection_db.commit()
    connection_db.close()



@bot.message_handler(commands=['notes'])
def notes(message):
        n = bot.send_message(message.chat.id, 'напиши что нибудь')
        bot.register_next_step_handler(n, save_notes)
    
        
       
        
        

def save_notes(message):
    bot.send_message(message.chat.id,'Я ввел твой текст в себя.Пропищи /get_notes чтобы получить его')

    connection_db = sqlite3.connect("database3.db")
    cursor = connection_db.cursor()



    cursor.execute(f"insert into answers (answer, correct_answers) values (?, ?)", (message.text, message.text  ))
    connection_db.commit()
    connection_db.close()



@bot.message_handler(commands = ['phy'])
def phy(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn10 = types.KeyboardButton(random.choice(numbers))
    btn20 = types.KeyboardButton(random.choice(numbers))
    btn30 = types.KeyboardButton(u)
    markup.add(btn10, btn20, btn30)
    bot.send_message(message.from_user.id, f'вот твоя задача, выбери ответ: {y}', reply_markup=markup)



@bot.message_handler(commands = ['math'])
def math(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn11 = types.KeyboardButton(random.choice(numbers))
    btn21 = types.KeyboardButton(random.choice(numbers))
    btn32 = types.KeyboardButton(x)
    markup.add(btn11, btn21, btn32)
    bot.send_message(message.from_user.id, f'вот твоя задача, выбери ответ: {z}', reply_markup=markup)







@bot.message_handler(commands = ['link'])
def link(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    # btn1 = types.KeyboardButton('Предметы')
    btn2 = types.KeyboardButton('Задачки')
    btn3 = types.KeyboardButton('Сделать записи')
    markup.add( btn2, btn3)
    bot.send_message(message.from_user.id, "Узнать формулы по алгебре, геометриии, вис, физике, химии. Русскому\n Порешать случайные задачки для улучшения знаний", reply_markup=markup)

@bot.message_handler(content_types=['text'])
def get_text_messages(message):
    if message.text == 'Предметы':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn3 = types.KeyboardButton("Русский")
        btn3 = types.KeyboardButton("Математика1")
        btn7 = types.KeyboardButton("Химия")
        btn8 = types.KeyboardButton("Физика")
        markup.add( btn3, btn7, btn8)
        bot.send_message(message.from_user.id, 'Выбери предмет', reply_markup=markup)
    elif message.text == 'Математика1':
        bot.send_message(message.from_user.id, f'Формулы:{get_algebra(algebra_url)}')

    if message.text == 'Задачки':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton(1)
        btn3 = types.KeyboardButton("Математика")
        btn7 = types.KeyboardButton("Химия")
        btn8 = types.KeyboardButton("Физика")
        markup.add( btn3,btn1, btn7, btn8)
        bot.send_message(message.from_user.id, 'Выбери предмет', reply_markup=markup)
    elif message.text == 'Математика':
        bot.send_message(message.from_user.id, 'чтобы порешать задачи пропиши /math')

    elif message.text == 'Физика':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bot.send_message(message.from_user.id, 'чтобы порешать задачи напиши /phy')

    if message.text == 'Сделать записи':
        bot.send_message(message.from_user.id, 'чтобы сделать записи напиши /notes')
       
if __name__ == "__main__":
    print("Бот запущен")
    bot.infinity_polling()















































































































