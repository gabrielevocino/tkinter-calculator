import tkinter as tk

first_number = None
operator = None
current_value = '0'
reset_next = False


def calculate(num1, oper, num2):
    if oper == '+':
        result = float(num1) + float(num2)
    elif oper == '-':
        result = float(num1) - float(num2)
    elif oper == '*':
        result = float(num1) * float(num2)
    elif oper == '/':
        if float(num2) == 0:
            result = 'err'
        else:
            result = float(num1) / float(num2)
    else:
        result = 'err'

    if result != 'err':
        if int(result) == float(result):
            result = int(result)
        else:
            result = float(result)
    return result

def clicked_digit(digit):
    global current_value, reset_next, first_number

    if reset_next and operator is None:
        current_value = '0'
        first_number = None
        reset_next = False
        return "0"
    elif reset_next:
        current_value = '0'
        reset_next = False
        return "0"

    if current_value == '0':
        current_value = digit
        print(f'Clicked digit(1): {first_number}, {operator}, {current_value}, {reset_next}')
    else:
        current_value = current_value + digit
        print(f'Clicked digit(2): {first_number}, {operator}, {current_value}, {reset_next}')

    return current_value

def clicked_operator(op):
    global first_number, reset_next, operator, current_value

    if first_number is None:
        first_number = current_value
        current_value = '0'
        operator = op
        print(f'Clicked operator(1): {first_number}, {operator}, {current_value}, {reset_next}')
        return "0"

    elif not reset_next:

        if first_number is None or first_number == 'err' or operator is None:
            result = 'err'
            first_number = None
            reset_next = True
        else:
            result = calculate(first_number, operator, current_value)
        first_number = result
        reset_next = True
        current_value = '0'
        operator = op
        print(f'Clicked operator(2):{first_number}, {operator}, {current_value}, {reset_next}')
        return result

    else:
        operator = op
        print(f'Clicked operator(3): {first_number}, {operator}, {current_value}, {reset_next}')

def cancel():
    global first_number, operator, reset_next, current_value

    first_number = None
    operator = None
    reset_next = False
    current_value = '0'
    print(f'Clicked cancel: {first_number}, {operator}, {current_value}, {reset_next}')
    return "0"

def clicked_equal():
    global first_number, operator, reset_next, current_value

    if first_number is None or first_number == 'err' or operator is None:
        result = 'err'
        first_number = None
        reset_next = True

    else:
        result = calculate(first_number, operator, current_value)
        first_number = result
        operator = None
        reset_next = True
        current_value = '0'
    
    print(f'Clicked equal: {first_number}, {operator}, {current_value}, {reset_next}')
    return result

def clicked_comma():
    global current_value, reset_next, operator, first_number

    if current_value == 'err':
        return

    if reset_next and operator is None:
        current_value = '0.'
        first_number = None
        reset_next = False
    elif '.' not in current_value:
        current_value = current_value + '.'
        reset_next = False

    print(f'Clicked comma: {first_number}, {operator}, {current_value}, {reset_next}')
    return current_value

def clicked_delete():
    global current_value

    if len(current_value) == 1:
        current_value = '0'
    elif not current_value == 'err':
        current_value = current_value[:-1]
    else:
        current_value = 'err'
    print(f'Clicked delete: {first_number}, {operator}, {current_value}, {reset_next}')
    return current_value

def clicked_perc():
    global current_value, first_number

    if first_number is not None and first_number != 'err' and current_value == '0':
        first_number = str(float(first_number) / 100)
        return first_number
    elif not current_value == 'err':
        current_value = str(float(current_value) / 100)
        return current_value
    else:
        current_value = 'err'
        return current_value
    print(f'Clicked percentage: {first_number}, {operator}, {current_value}, {reset_next}')

def clicked_neg():
    global current_value, first_number

    if first_number is not None and first_number != 'err' and current_value == '0':
        first_number = float(first_number) * -1
        if int(first_number) == float(first_number):
            first_number = str(int(first_number))
        else:
            first_number = str(float(first_number))
        return first_number
    elif not current_value == 'err':
        current_value = float(current_value) * -1
        if int(current_value) == float(current_value):
            current_value = str(int(current_value))
        else:
            current_value = str(float(current_value))
        return current_value
    else:
        current_value = 'err'
        return current_value
    print(f'Clicked negative: {first_number}, {operator}, {current_value}, {reset_next}')