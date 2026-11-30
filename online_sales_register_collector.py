import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__name_items.append(name)
            self.__number_items += 1

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.__name_items.remove(name)
            self.__number_items -= 1

    def check_amount(self):
        total = []
        for item in self.__name_items:
            total.append(self.__item_price[item])
        if len(total) > 10:
            return sum(total) - sum(total) * 0.1
        else:
            return sum(total)

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for key, value in self.__tax_rate.items():
            if value == 20 and key in self.__name_items:
                twenty_percent_tax.append(key)
                total.append(self.__item_price[key])

        if len(twenty_percent_tax) > 10:
            total_sum = sum(total) - sum(total) * 0.1
            return total_sum * 0.2
        else:
            total_sum = sum(total)
            return total_sum * 0.2

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []

        for key, value in self.__tax_rate.items():
            if value == 10 and key in self.__name_items:
                ten_percent_tax.append(key)
                total.append(self.__item_price[key])

        if len(ten_percent_tax) > 10:
            total_sum = sum(total) - sum(total) * 0.1
            return total_sum * 0.1
        else:
            total_sum = sum(total)
            return total_sum * 0.1

    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()

    @staticmethod
    def get_telephone_number(telephone_number):
        if type(telephone_number) is not int:
            raise ValueError('Необходимо ввести цифры')
        elif len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        else:
            return f'+7{telephone_number}'

    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [['часы', lambda x: x.hour], 
                ['минуты', lambda x: x.minute], 
                ['день', lambda x: x.day], 
                ['месяц', lambda x: x.month], 
                ['год', lambda x: x.year]]

        for x in date:
            date_and_time.append(f'{x[0]}: {x[1](now)}')

        return date_and_time

register_collector = OnlineSalesRegisterCollector()
print(register_collector.name_items)
print(register_collector.number_items)
register_collector.add_item_to_cheque('чипсы')
register_collector.add_item_to_cheque('кефир')
print(register_collector.check_amount())
print(register_collector.twenty_percent_tax_calculation())
print(register_collector.ten_percent_tax_calculation())
print(register_collector.total_tax())
print(register_collector.get_telephone_number(2224445570))
print(register_collector.get_date_and_time())