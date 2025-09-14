from customer import Customer
from operator import Operator
from bill import Bill

customers = []
operators = []

def menu():
    print("\n--- МЕНЮ ---")
    print("1. Створити нового клієнта")
    print("2. Створити нового оператора")
    print("3. Дзвінок")
    print("4. Повідомлення")
    print("5. Інтернет")
    print("6. Оплата рахунку")
    print("7. Змінити оператора клієнта")
    print("8. Змінити ліміт рахунку клієнта")
    print("9. Показати стан клієнтів")
    print("0. Вихід")

def main():
    while True:
        menu()
        choice = input("Ваш вибір: ")

        if choice == "1":
            ID = len(customers)
            name = input("Ім'я: ")
            age = int(input("Вік: "))
            op_id = int(input("ID оператора: "))
            limit = float(input("Ліміт рахунку: "))
            if 0 <= op_id < len(operators):
                bill = Bill(limit)
                c = Customer(ID, name, age, operators[op_id], bill)
                customers.append(c)
                print(f"Клієнт {name} створений з ID {ID}")
            else:
                print("Невірний ID оператора.")

        elif choice == "2":
            ID = len(operators)
            t = float(input("Ціна хвилини розмови: "))
            m = float(input("Ціна повідомлення: "))
            n = float(input("Ціна 1MB інтернету: "))
            d = int(input("Знижка (%): "))
            op = Operator(ID, t, m, n, d)
            operators.append(op)
            print(f"Оператор створений з ID {ID}")

        elif choice == "3":
            c1 = int(input("ID першого клієнта: "))
            c2 = int(input("ID другого клієнта: "))
            mins = int(input("Хвилини: "))
            if c1 < len(customers) and c2 < len(customers):
                customers[c1].talk(mins, customers[c2])

        elif choice == "4":
            c1 = int(input("ID відправника: "))
            c2 = int(input("ID отримувача: "))
            qty = int(input("Кількість повідомлень: "))
            if c1 < len(customers) and c2 < len(customers):
                customers[c1].message(qty, customers[c2])

        elif choice == "5":
            c1 = int(input("ID клієнта: "))
            mb = float(input("Кількість MB: "))
            if c1 < len(customers):
                customers[c1].connection(mb)

        elif choice == "6":
            c1 = int(input("ID клієнта: "))
            amount = float(input("Сума оплати: "))
            if c1 < len(customers):
                customers[c1].bill.pay(amount)
                print("Оплата проведена.")

        elif choice == "7":
            c1 = int(input("ID клієнта: "))
            op_id = int(input("Новий ID оператора: "))
            if c1 < len(customers) and op_id < len(operators):
                customers[c1].setOperator(operators[op_id])
                print("Оператор змінений.")

        elif choice == "8":
            c1 = int(input("ID клієнта: "))
            new_limit = float(input("Новий ліміт: "))
            if c1 < len(customers):
                customers[c1].bill.changeTheLimit(new_limit)
                print("Ліміт змінений.")

        elif choice == "9":
            for c in customers:
                print(f"[ID:{c.ID}] {c.name}, Вік: {c.age}, Оператор:{c.operator.ID}, Борг:{c.bill.getCurrentDebt():.2f}, Ліміт:{c.bill.getLimitingAmount()}")

        elif choice == "0":
            break
        else:
            print("Невірний вибір!")

if __name__ == "__main__":
    main()
