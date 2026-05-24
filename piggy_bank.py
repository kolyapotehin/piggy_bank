import csv

categories = ['Здоровье', 'Хобби', 'Техника', 'Работа']
goals = []

class Goal():
    def __init__(self, name, target_amount, category):

        if category not in categories:
            print(f'Такой категории нет, выберете из {categories}')
            return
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
    

    
#Удаление цели
def delete_goal(goal_name):
    for goal in goals:
        if goal.name == goal_name:
            goals.remove(goal)
            print(f'Цель {goal_name} удалена')
        else:
            print(f'Цель {goal_name} не найдена')

        
goal1 = Goal('Ноутбук', 1000, 'Техника')
goal2 = Goal('Ноутбуки', 1000, 'Техника')
goals.append(goal1)
goals.append(goal2)


delete_goal('Ноутбук')
for goal in goals:
    print(f'Название целей {goal.info()}')






    

