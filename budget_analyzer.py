import csv
from pathlib import Path
import pandas as pd
from datetime import date

TYPE_EXPENSES = {1: 'расход', 2: 'доход'}
CATEGORY_EXPENSES = {1: 'Питание', 2: 'Здоровье', 3: 'Подписки', 4: 'Одежда, обувь и аксессуары', 5: 'Жильё', 6: 'Красота и быт',
                     7: 'Кафе и рестораны', 8: 'Развлечения (в т.ч. в интернете)', 9: 'Питомец', 10: 'Психолог', 11: 'Клининг',
                     12: 'Общественный транспорт', 13: 'Связь и интернет', 14: 'Непредвиденные покупки', 15: 'Нежелательные траты + кредиты'}
CATEGORY_INCOME = {1: 'Зарплата', 2: 'Возвраты', 3: 'Дополнительный доход'}

expenses = []


def load_data_from_csv(filename):
    file_path = Path(filename)
    
    if not file_path.exists():
        create_file(filename)

    if file_path.exists():
        with open(file_path, 'r', newline='', encoding='utf-8') as file:
            # читаем существующие данные
            df = pd.read_csv(file_path)

            print(f"Данные в файле:\n {df}" if len(df) > 1 else 'Файл пустой')
            
            return df


def create_file(filename):
    file_path = Path(filename)
    
    if not file_path.exists():
        with open(file_path, 'w+', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)

            writer.writerow(['date', 'type', 'category', 'amount', 'description'])
            file.flush()

            print("Создан новый файл с заголовками: дата, тип, категория, сумма, комментарий")

        

def add_transaction(type_expens: int):
    
    if type_expens == 1:
        print("Категории расходов")
        for key, value in CATEGORY_EXPENSES.items():
            print(f"{key} - {value}")
        category_transaction = CATEGORY_EXPENSES[int(input("Выберите категорию:"))]
    else:
        print("Категории доходов")
        for key, value in CATEGORY_INCOME.items():
            print(f"{key} - {value}")
        category_transaction = CATEGORY_INCOME[int(input("Выберите категорию:"))]
    
    amount_transaction = float(input("Сумма: "))
    desc_transaction = input("Описание (необезательно): ")

    return {
        'date': [date.today().strftime("%d.%m.%Y")], 
        'type': [TYPE_EXPENSES[type_expens]], 
        'category': [category_transaction], 
        'amount': [amount_transaction], 
        'description': [desc_transaction]
    }



def show_balance():
    ...


def show_stats():
    ...


def save_to_csv(filename, data):
    file_path = Path(filename)
    with open(file_path, 'a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            
            row = [
                data['date'],
                data['type'],
                data['category'],
                data['amount'],
                data['description']
            ]

            writer.writerow(row)
            file.flush()


def main():
    
    #manage_file('expenses.csv')
    #create_file('expenses.csv')
    #expenses.append(add_transaction())
    #print(expenses)
    #save_to_csv('expenses.csv', expenses[0])

    df = load_data_from_csv('expenses1.csv')

    while True:
        action = int(input('Выберите действие:\n1. Добавить расход\n2. Добавить доход\n3. Показать все транзакции\n4. Показать баланс\n5. Сохранить в csv\n6. Выйти\n'))

        match action:
            case 1:
                #df_temp = pd.concat([df, add_transaction()], ignore_index=True)
                expenses.append(add_transaction(1))
                print(expenses)
            case 2:
                expenses.append(add_transaction(2))
                print(expenses)
            case 3:
                show_balance()
            case 4:
                show_balance()
            case 5:
                save_to_csv()
            case 6:
                ...
        

        finish = input("\nХотите продолжить? (да/нет): ").strip().lower()
        if finish not in ["да", "yes", "y", "д"]:
            print("До встречи! 👋")
            break

    

    



if __name__ == "__main__":
    main()