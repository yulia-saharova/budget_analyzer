import csv
from pathlib import Path


expenses = []



def manage_file(filename):
    file_path = Path(filename)
    
    if file_path.exists():
        with open(file_path, 'r+', newline='', encoding='utf-8') as file:
            # читаем существующие данные
            reader = csv.reader(file) 
            data = list(reader)

            print("В файле", data)
            
            # перенос указателя в конец файла
            file.seek(0, 2) 
            
            return data
        
    else:
        with open(file_path, 'w+', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)

            writer.writerow(['date', 'type', 'category', 'amount', 'description'])
            file.flush()

            print("Создан новый файл с заголовками")
            #return [['date', 'category', 'amount', 'description']]
        

def add_transaction():
    type_expens = input("Тип (доход/расход): ")
    category_expens = input("Категория: ")
    amount_expens = float(input("Сумма: "))
    desc_expens = input("Описание (необезательно): ")

    return {
        'date': '2024-01-15',  # Здесь должна быть реальная дата
        'type': type_expens, 
        'category': category_expens, 
        'amount': amount_expens, 
        'description': desc_expens
    }

    # expenses.append({'date': 2, 'type': type_expens, 'category': category_expens, 'amount': amount_expens, 'description': desc_expens})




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
    expenses.append(add_transaction())
    print(expenses)
    save_to_csv('expenses.csv', expenses[0])


if __name__ == "__main__":
    main()