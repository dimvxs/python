print("Hello world")
#python - интерпретатор (REPL)
#py - запуск из командной строки
#python -m venv venv - создание виртуального окружения
#venv\Scripts\activate - активация виртуального окружения
#deactivate - деактивация виртуального окружения
#pip install <package> - установка пакета
#pip list - список установленных пакетов
#pip freeze > requirements.txt - сохранение списка пакетов в файл
#pip install -r requirements.txt - установка пакетов из файла
#python project.py - запуск скрипта
#python -m pip install --upgrade pip - обновление pip
#python -m venv venv --clear - очистка виртуального окружения
#python -m venv venv --upgrade - обновление виртуального окружения
#python-3 4GL, мультипарадигмальный, основная парадигма - функциональная 
#типизация динамическая, сильная, переменная на запись
#обьявление переменных не требуется, задается инициализацией 


# x = 10
# print (x, type(x))

# x = 10 + 3j
# print (x, type(x))
# print (2 ** 100)
# print (2 ** 2.0)

y = 10
while y > 0:    
    print(y, end=' ')
    y -= 1
else:
    print(y)