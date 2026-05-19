class Goal():
    def __init__(self, name, target_amount, category):
        self.name = name
        self.target_amount = target_amount
        self.current_balance = 0
        self.category = category
        self.status = 'В процессе'
#пополнение
    def add_money(self, amount):
        if self.current_balance + amount <= self.target_amount:
            self.current_balance += amount
        else:
            self.current_balance = self.target_amount

#списание

    def debeting_money(self, amount):
        if amount <= self.current_balance:
            self.current_balance -= amount
        else:
            print(f'Снятие {amount} невозможно, баланс {self.current_balance}')



#info
    def info(self):
        return {'Название': self.name,
                'Цель': self.target_amount,
                'Баланс': self.current_balance,
                'Категория': self.category,
                'Статус': self.status}
        
goal = Goal('Ноутбук', 1000, 'Техника')
goal.add_money(500)
goal.debeting_money(300)
goal.debeting_money(300)
print(goal.info())




    

