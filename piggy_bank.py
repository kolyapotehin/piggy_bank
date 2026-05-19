import csv

class Goal():
    def __init__(self, name, target_amount, category):
        self.name = name
        self.target_amount = target_amount
        self.current_balance = 0
        self.category = category
        self.status = 'В процессе'
#пополнение
    def add_money(self, amount):
        self.current_balance += amount
        self.update_status()

#списание

    def debeting_money(self, amount):
        if amount <= self.current_balance:
            self.current_balance -= amount
        else:
            print(f'Снятие {amount} невозможно, баланс {self.current_balance}')

#прогресс
    def get_progress(self):
        return (self.current_balance/self.target_amount) * 100
    
#Статус

    def update_status(self):
        if self.current_balance >= self.target_amount:
            self.status = 'Выполнена'
        



#info
    def info(self):
        return {'Название': self.name,
                'Цель': self.target_amount,
                'Баланс': self.current_balance,
                'Категория': self.category,
                'Статус': self.status,
                'Прогресс': f'{self.get_progress():.2f}%'}
        
goal = Goal('Ноутбук', 1000, 'Техника')
goal.add_money(500)
goal.debeting_money(300)
goal.add_money(900)
print(goal.info())




    

