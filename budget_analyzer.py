import csv
from pathlib import Path
import pandas as pd
from datetime import date

TYPE_EXPENSES = {1: 'расход', 2: 'доход'}
CATEGORY_EXPENSES = {1: 'Питание', 2: 'Здоровье', 3: 'Подписки', 4: 'Одежда, обувь и аксессуары', 5: 'Жильё', 6: 'Красота и быт',
                     7: 'Кафе и рестораны', 8: 'Развлечения (в т.ч. в интернете)', 9: 'Питомец', 10: 'Психолог', 11: 'Клининг',
                     12: 'Общественный транспорт', 13: 'Связь и интернет', 14: 'Непредвиденные покупки', 15: 'Нежелательные траты + кредиты'}
CATEGORY_INCOME = {1: 'Зарплата', 2: 'Возвраты', 3: 'Дополнительный доход'}

FILENAME = 'expenses2.csv'


def load_data_from_csv(filename) -> pd.DataFrame:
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

            writer.writerow(['Дата', 'Тип', 'Категория', 'Сумма', 'Комментарий'])
            file.flush()

            print("Создан новый файл с заголовками: дата, тип, категория, сумма, комментарий")

        

def add_transaction(type_expens: int) -> dict:
    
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
        'Дата': date.today().strftime("%d.%m.%Y"), 
        'Тип': TYPE_EXPENSES[type_expens], 
        'Категория': category_transaction, 
        'Сумма': amount_transaction, 
        'Комментарий': desc_transaction
    }



def show_balance(dataF: pd.DataFrame) -> float:
    if len(dataF) > 1:
        prihod = dataF[dataF['Тип'] == 'доход']['Сумма'].sum()
        rashod = dataF[dataF['Тип'] == 'расход']['Сумма'].sum()

        # or 0 заменит None, 0, False на 0
        return (prihod or 0) - (rashod or 0)
    else:
        return 0


def show_transactions():
    print()


def show_stats():
    ...


def save_to_csv(filename, data):
    try:
        data.to_csv(filename, index=False, encoding='utf-8-sig')
        print("Сохранение успешно!")
    except Exception as e:
        print(f"Ошибка при сохранении: {e}")



def main():
    

    df = load_data_from_csv(FILENAME)

    while True:
        action = int(input('Выберите действие:\n1. Добавить расход\n2. Добавить доход\n3. Показать все транзакции\n4. Показать баланс\n5. Сохранить в csv\n6. Выйти\n'))

        match action:
            case 1:
                #df_temp = pd.concat([df, add_transaction()], ignore_index=True)
                df.loc[len(df)] = add_transaction(1)
                print(df)
            case 2:
                df.loc[len(df)] = add_transaction(2)
                print(df)
            case 3:
                print(df)
            case 4:
                print(f'Ваш баланс: {show_balance(df)}')
            case 5:
                save_to_csv(FILENAME, df)
            case 6:
                break
        

        finish = input("\nХотите продолжить? После завершения все изменения будут сохранены (да/нет): ").strip().lower()
        if finish not in ["да", "yes", "y", "д", "lf"]:
            save_to_csv(FILENAME, df)
            print("До встречи! 👋")
            break

    

    



if __name__ == "__main__":
    main()