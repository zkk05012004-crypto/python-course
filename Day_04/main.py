# number = 1
# while number <= 10:
#     print(number)
#     number = number + 1


# for i in range(1,11):
#     print (i)


# for i in range(1,21):
#     if i % 2 == 0:
#         continue
#     print(i)


# for i in range(1,21):
#     if i % 2 == 0:
#         continue
#     print(i)


# number = int(input("Введите число:"))
# for i in range(1,11):
#     result = number * i
#     print(number, "х", i, "=", result)

# for number in range (1,11):
#     for i in range(1,11):
#         result = number * i
#         print(number, "х", i ,"=", result)


# start = int(input("Введите начало:"))
# end = int(input("Введите конец:"))
# for i in range(start, end + 1):
#     print(i)


# start = int(input("Введите начало:"))
# end = int(input("Введите конец:"))
# step  = int(input("Введите шаг:"))
# for i in range(start, end + 1, step):
#     print(i)


# while True:
#     world = input("Введите слово:")

#     if world == "stop":
#         break

# print("Вы вывели:", world)    


# for i in range(1,21):
#     if i == 5:
#         continue
#     print(i)


# import random

# difficulty = int(input("Выберете сложность:"))

# if difficulty == 1:
#     max_number = 10
#     attempts = 5
# elif difficulty == 2:
#     max_number = 50
#     attempts = 7
# elif difficulty == 3:
#     max_number = 100
#     attempts = 10
# else:
#     print("Неверная сложность")
#     exit()

# secret_number = random.randint(1, max_number)

# for attempt in range(1, attempts + 1):
#     print("Попытка", attempt, "из", attempts)

#     guess = int(input("Введите число:"))

#     if guess == secret_number:
#         print("Вы угадали!")
#     elif guess < secret_number:
#         print("Загаданное число больше")
#     else:
#         print("Загаданное число меньше")
# else: 
#     print("Попытки закончились!")
#     print("Загаданное число было:", secret_number)



# error = 0

# print("Выберете бургер:")
# print("1 - Классический: 250")
# print("2 - Сырный: 320")
# print("3 - Двойной: 450")

# burger = int(input("Введите номер бургера:"))
# if burger == 1:
#     burger_price = 250
# elif burger == 2:
#     burger_price = 320
# elif burger == 3:
#     burger_price = 450
# else:
#     print("Ошибка: неверный бургер")
#     error = 1

# print("Выберите картошку:")
# print("0 - Без картошки: 0")
# print("1 - Маленькая: 120")
# print("2 - Большая: 180")

# fries = int(input("Введите номер картошки:"))
# if fries == 0:
#     fries_price = 0
# elif fries == 1:
#     fries_price = 120
# elif fries == 2:
#     fries_price = 180
# else: 
#     print("Ошибка: неверный выбор картошки")
#     error = 1


# print("Выберите напиток:")
# print("0 - Без напитка: 0")
# print("1 - Чай: 80")
# print("2 - Кола: 120")

# drink = int(input("Введите номер напитка:"))

# if drink == 0:
#     drink_price = 0
# elif drink == 1:
#     drink_price = 80
# elif drink == 2:
#     drink_price = 120
# else: 
#     print("Ошибка: неверный выбор напитка")
#     error = 1

# if error == 0:

#     products_total = burger_price + fries_price + drink_price
#     print("Ваш заказ на сумму:" , products_total)


# print("Вам нужна доставка?")
# print("0 - Нет")
# print("1 - Да")

# delivery = int(input("Выберите цифру:"))

# if delivery == 0:
#     delivery_price = 0
# elif delivery == 1:   
#     if products_total >= 700:
#         delivery_price = 0
#     else:
#         delivery_price = 200
# else:
#     print("Ошибка: неверный выбор доставки")
#     error = 1

# if error == 0:
#     total_with_delivery = products_total + delivery_price

# print("Ваша сумма заказа с учетом доставки:" , total_with_delivery) 


# promocode = int(input("Ваш прокод, если нет промокода введите 0:"))

# if promocode == 0:
#     discount_price = 0
# elif promocode == 2026:
#     discount_price = 100
# else:
#     print("Неверный прокод")
#     discount_price = 0

# if error == 0:
#     final_price = products_total + delivery_price - discount_price

#     print("----- ЧЕК-----")
#     print("Бургер:" , burger_price)
#     print("Картошка:" , fries_price)
#     print("Напиток:" , drink_price)
#     print("Сумма товаров:" , products_total)
#     print("Доставка:", delivery_price)
#     print("Скидка:" , discount_price)
#     print("Итого к оплате:" , final_price)
#     print("Заказ оформлен!")
# else:
#     print("Заказ не оформлен")