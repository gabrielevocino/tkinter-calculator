import tkinter as tk

first_number = None
operator = None
current_value = '0'
reset_next = False

def update_label(text):
    label.config(text=text)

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

    if reset_next and operator == None:
        current_value = '0'
        first_number = None
        reset_next = False
        update_label('0')
    elif reset_next:
        current_value = '0'
        reset_next = False
        update_label('0')

    if current_value == '0':
        current_value = digit
        print(f'Clicked digit(1): {first_number}, {operator}, {current_value}, {reset_next}')
    else:
        current_value = current_value + digit
        print(f'Clicked digit(2): {first_number}, {operator}, {current_value}, {reset_next}')

    label.config(text=current_value)

def clicked_operator(op):
    global first_number, reset_next, operator, current_value

    if first_number is None:
        first_number = current_value
        current_value = '0'
        operator = op
        update_label('0')
        print(f'Clicked operator(1): {first_number}, {operator}, {current_value}, {reset_next}')

    elif not reset_next:

        if first_number is None or first_number == 'err' or operator is None:
            result = 'err'
            first_number = None
            reset_next = True
        else:
            result = calculate(first_number, operator, current_value)
        label.config(text=result)
        first_number = result
        reset_next = True
        current_value = '0'
        operator = op
        print(f'Clicked operator(2):{first_number}, {operator}, {current_value}, {reset_next}')

    else:
        operator = op
        print(f'Clicked operator(3): {first_number}, {operator}, {current_value}, {reset_next}')

def cancel():
    global first_number, operator, reset_next, current_value

    first_number = None
    operator = None
    reset_next = False
    current_value = '0'
    update_label('0')
    print(f'Clicked cancel: {first_number}, {operator}, {current_value}, {reset_next}')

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
    
    label.config(text=result)
    print(f'Clicked equal: {first_number}, {operator}, {current_value}, {reset_next}')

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

    update_label(current_value)
    print(f'Clicked comma: {first_number}, {operator}, {current_value}, {reset_next}')

def clicked_delete():
    global current_value

    if len(current_value) == 1:
        current_value = '0'
    elif not current_value == 'err':
        current_value = current_value[:-1]
    else:
        current_value = 'err'
    update_label(current_value)
    print(f'Clicked delete: {first_number}, {operator}, {current_value}, {reset_next}')

def clicked_perc():
    global current_value, first_number

    if first_number is not None and first_number != 'err' and current_value == '0':
        first_number = str(float(first_number) / 100)
        update_label(first_number)
    elif not current_value == 'err':
        current_value = str(float(current_value) / 100)
        update_label(current_value)
    else:
        current_value = 'err'
        update_label(current_value)
    print(f'Clicked percentage: {first_number}, {operator}, {current_value}, {reset_next}')

def clicked_neg():
    global current_value, first_number

    if first_number is not None and first_number != 'err' and current_value == '0':
        first_number = float(first_number) * -1
        if int(first_number) == float(first_number):
            first_number = str(int(first_number))
        else:
            first_number = str(float(first_number))
        update_label(first_number)
    elif not current_value == 'err':
        current_value = float(current_value) * -1
        if int(current_value) == float(current_value):
            current_value = str(int(current_value))
        else:
            current_value = str(float(current_value))
        update_label(current_value)
    else:
        current_value = 'err'
        update_label(current_value)
    print(f'Clicked negative: {first_number}, {operator}, {current_value}, {reset_next}')

root = tk.Tk()
root.title('Calculator')

label = tk.Label(root, text='0', anchor='e')
label.grid(row=0, column=0, columnspan=4, sticky='ew')

button_del = tk.Button(root, text='DEL', command= clicked_delete, width=3)
button_del.grid(row=1, column=0)

button_ac = tk.Button(root, text='AC', command= cancel, width=3)
button_ac.grid(row=1, column=1)

button_perc = tk.Button(root, text='%', command= clicked_perc, width=3)
button_perc.grid(row=1, column=2)

button_div = tk.Button(root, text='/', command= lambda: clicked_operator('/'), width=3)
button_div.grid(row=1, column=3)

button7 = tk.Button(root, text='7', command= lambda: clicked_digit('7'), width=3)
button7.grid(row=2, column=0)

button8 = tk.Button(root, text='8', command= lambda: clicked_digit('8'), width=3)
button8.grid(row=2, column=1)

button9 = tk.Button(root, text='9', command= lambda: clicked_digit('9'), width=3)
button9.grid(row=2, column=2)

button_mult = tk.Button(root, text='*', command= lambda: clicked_operator('*'), width=3)
button_mult.grid(row=2, column=3)

button4 = tk.Button(root, text='4', command= lambda: clicked_digit('4'), width=3)
button4.grid(row=3, column=0)

button5 = tk.Button(root, text='5', command= lambda: clicked_digit('5'), width=3)
button5.grid(row=3, column=1)

button6 = tk.Button(root, text='6', command= lambda: clicked_digit('6'), width=3)
button6.grid(row=3, column=2)

button_minus = tk.Button(root, text='-', command= lambda: clicked_operator('-'), width=3)
button_minus.grid(row=3, column=3)

button1 = tk.Button(root, text='1', command= lambda: clicked_digit('1'), width=3)
button1.grid(row=4, column=0)

button2 = tk.Button(root, text='2', command= lambda: clicked_digit('2'), width=3)
button2.grid(row=4, column=1)

button3 = tk.Button(root, text='3', command= lambda: clicked_digit('3'), width=3)
button3.grid(row=4, column=2)

button_plus = tk.Button(root, text='+', command= lambda: clicked_operator('+'), width=3)
button_plus.grid(row=4, column=3)

button_neg = tk.Button(root, text='+/-', command= clicked_neg, width=3)
button_neg.grid(row=5, column=0)

button0 = tk.Button(root, text='0', command= lambda: clicked_digit('0'), width=3)
button0.grid(row=5, column=1)

button_comma = tk.Button(root, text=',', command= clicked_comma, width=3)
button_comma.grid(row=5, column=2)

button_equal = tk.Button(root, text='=', command= clicked_equal, width=3)
button_equal.grid(row=5, column=3)

root.mainloop()