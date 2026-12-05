class CalcEngine:

    def __init__(self) -> None:

        self.first_number = None
        self.operator = None
        self.current_value = '0'
        self.reset_next = False
        self.result = None

    def calculate(self, num1, oper, num2):

        if oper == '+':
            self.result = float(num1) + float(num2)
        elif oper == '-':
            self.result = float(num1) - float(num2)
        elif oper == '*':
            self.result = float(num1) * float(num2)
        elif oper == '/':
            if float(num2) == 0:
                self.result = 'err'
            else:
                self.result = float(num1) / float(num2)
        else:
            self.result = 'err'

        if self.result != 'err':
            if int(self.result) == float(self.result):
                self.result = int(self.result)
            else:
                self.result = float(self.result)
        return self.result

    def clicked_digit(self, digit):

        if self.reset_next and self.operator is None:
            self.current_value = '0'
            self.first_number = None
            self.reset_next = False
            return "0"
        elif self.reset_next:
            self.current_value = '0'
            self.reset_next = False
            return "0"

        if self.current_value == '0':
            self.current_value = digit
            print(f'Clicked digit(1): {self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')
        else:
            self.current_value = self.current_value + digit
            print(f'Clicked digit(2): {self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')

        return self.current_value

    def clicked_operator(self, op):

        if self.first_number is None:
            self.first_number = self.current_value
            self.current_value = '0'
            self.operator = op
            print(f'Clicked self.operator(1): {self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')
            return "0"

        elif not self.reset_next:

            if self.first_number is None or self.first_number == 'err' or self.operator is None:
                self.result = 'err'
                self.first_number = None
                self.reset_next = True
            else:
                self.result = self.calculate(self.first_number, self.operator, self.current_value)
            self.first_number = self.result
            self.reset_next = True
            self.current_value = '0'
            self.operator = op
            print(f'Clicked self.operator(2):{self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')
            return self.result

        else:
            self.operator = op
            print(f'Clicked self.operator(3): {self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')
            return str(self.first_number)

    def cancel(self):

        self.first_number = None
        self.operator = None
        self.reset_next = False
        self.current_value = '0'
        print(f'Clicked cancel: {self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')
        return "0"

    def clicked_equal(self):

        if self.first_number is None or self.first_number == 'err' or self.operator is None:
            self.result = 'err'
            self.first_number = None
            self.reset_next = True

        else:
            self.result = self.calculate(self.first_number, self.operator, self.current_value)
            self.first_number = self.result
            self.operator = None
            self.reset_next = True
            self.current_value = '0'
        
        print(f'Clicked equal: {self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')
        return self.result

    def clicked_comma(self):

        if self.current_value == 'err':
            return self.current_value

        if self.reset_next and self.operator is None:
            self.current_value = '0.'
            self.first_number = None
            self.reset_next = False
        elif '.' not in self.current_value:
            self.current_value = self.current_value + '.'
            self.reset_next = False

        print(f'Clicked comma: {self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')
        return self.current_value

    def clicked_delete(self):

        if len(self.current_value) == 1:
            self.current_value = '0'
        elif not self.current_value == 'err':
            self.current_value = self.current_value[:-1]
        else:
            self.current_value = 'err'
        print(f'Clicked delete: {self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')
        return self.current_value

    def clicked_perc(self):

        if self.first_number is not None and self.first_number != 'err' and self.current_value == '0':
            self.first_number = str(float(self.first_number) / 100)
            return self.first_number
        elif not self.current_value == 'err':
            self.current_value = str(float(self.current_value) / 100)
            return self.current_value
        else:
            self.current_value = 'err'
            return self.current_value
        print(f'Clicked percentage: {self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')

    def clicked_neg(self):

        if self.first_number is not None and self.first_number != 'err' and self.current_value == '0':
            self.first_number = float(self.first_number) * -1
            if int(self.first_number) == float(self.first_number):
                self.first_number = str(int(self.first_number))
            else:
                self.first_number = str(float(self.first_number))
            return self.first_number
        elif not self.current_value == 'err':
            self.current_value = float(self.current_value) * -1
            if int(self.current_value) == float(self.current_value):
                self.current_value = str(int(self.current_value))
            else:
                self.current_value = str(float(self.current_value))
            return self.current_value
        else:
            self.current_value = 'err'
            return self.current_value
        print(f'Clicked negative: {self.first_number}, {self.operator}, {self.current_value}, {self.reset_next}')