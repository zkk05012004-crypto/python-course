
# expenses = []

# while True:

#     print("1. Добавить расход")
#     print("2. Показать статистику")
#     print("3. Фильтр по категориям")
#     print("4. Сохранить данные")
#     print("0. Выход")
#     print()

#     choice = input("Выберите действие: ")

#     if choice == "1":
#         print("Добавление расхода: ")

#         amount = int(input("Введите сумму: "))
#         category = input("Введите категорию: ")
#         description = input("Введите описание: ")

#         expense = [amount, category, description]
#         expenses.append(expense)

#         print()

#         print("Расход добавлен")
        



#     elif choice == "2":
#         print("Список расходов: ")
#         total = 0

#         if len(expenses) == 0:
#             print("Расходов пока нет")
#         else:
#             for expense in expenses:
#                 print("Сумма: ", expense [0])
#                 print("Категория: ", expense [1])
#                 print("Описание: ", expense [2])
#                 print()

#                 total = total + expense[0]

#             print("Всего расходов:", len(expenses))
#             print("Общая сумма расходов:", total)



#     elif choice == "3":
#         filter_category = input("Выберите категорию: ")
        
#         found = False

#         for expense in expenses:
#             if filter_category  == expense[1]:
#                 print("Сумма: ", expense [0])
#                 print("Категория: ", expense [1])
#                 print("Описание: ", expense [2])
#                 found = True

#         if found == False:
#             print("Расходов в такой категории нет")

        




#     elif choice == "4":
#         file = open("expenses.txt", "w", encoding="utf-8")

#         for expense in expenses:
#             file.write(str(expense[0]) + ";" + expense[1] + ";" + expense[2] + "\n")

#         file.close()

#         print("Данные сохранены")





#     elif choice == "0":
#         print("Вы вышли из системы")
#         break
#     else:
#         print("Ошибка: такой команды нет")

        