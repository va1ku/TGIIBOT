import telebot

bot = telebot.TeleBot(token='8605809882:AAFcRaLfOvukxwQ25BBDeM56sBBSDq8zBDE')

class Car:
    def __init__(self,spead,color,start = False):
        self.spead = spead
        self.color = color
        self.start = start
    def __str__(self):
        return (f'Цвет: {self.color} \n'
                f'Скорость: {self.spead} \n'
                f'Двигатель: {self.start}')
    def toggl_start(self):
        if self.start:
            self.start = False
        else:
            self.start = True


car_1 = Car(0,'red')
print(car_1)
car_1.toggl_start()
print(car_1)


@bot.message_handler(commands=['start'])
def send_message(message):
    print(message)



bot.polling(non_stop = True)