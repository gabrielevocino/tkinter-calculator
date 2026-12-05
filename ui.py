import tkinter as tk
import calculator

class Calculator:

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.engine = calculator.CalcEngine()
        self.root.title('Calculator')

        self.label = tk.Label(root, text='0', anchor='e')
        self.label.grid(row=0, column=0, columnspan=4, sticky='ew')

        self.button_del = tk.Button(root, text='DEL', command= self.clicked_delete, width=3)
        self.button_del.grid(row=1, column=0)

        self.button_ac = tk.Button(root, text='AC', command= self.cancel, width=3)
        self.button_ac.grid(row=1, column=1)

        self.button_perc = tk.Button(root, text='%', command= self.clicked_perc, width=3)
        self.button_perc.grid(row=1, column=2)

        self.button_div = tk.Button(root, text='/', command= lambda: self.clicked_operator('/'), width=3)
        self.button_div.grid(row=1, column=3)

        self.button7 = tk.Button(root, text='7', command= lambda: self.clicked_digit('7'), width=3)
        self.button7.grid(row=2, column=0)

        self.button8 = tk.Button(root, text='8', command= lambda: self.clicked_digit('8'), width=3)
        self.button8.grid(row=2, column=1)

        self.button9 = tk.Button(root, text='9', command= lambda: self.clicked_digit('9'), width=3)
        self.button9.grid(row=2, column=2)

        self.button_mult = tk.Button(root, text='*', command= lambda: self.clicked_operator('*'), width=3)
        self.button_mult.grid(row=2, column=3)

        self.button4 = tk.Button(root, text='4', command= lambda: self.clicked_digit('4'), width=3)
        self.button4.grid(row=3, column=0)

        self.button5 = tk.Button(root, text='5', command= lambda: self.clicked_digit('5'), width=3)
        self.button5.grid(row=3, column=1)

        self.button6 = tk.Button(root, text='6', command= lambda: self.clicked_digit('6'), width=3)
        self.button6.grid(row=3, column=2)

        self.button_minus = tk.Button(root, text='-', command= lambda: self.clicked_operator('-'), width=3)
        self.button_minus.grid(row=3, column=3)

        self.button1 = tk.Button(root, text='1', command= lambda: self.clicked_digit('1'), width=3)
        self.button1.grid(row=4, column=0)

        self.button2 = tk.Button(root, text='2', command= lambda: self.clicked_digit('2'), width=3)
        self.button2.grid(row=4, column=1)

        self.button3 = tk.Button(root, text='3', command= lambda: self.clicked_digit('3'), width=3)
        self.button3.grid(row=4, column=2)

        self.button_plus = tk.Button(root, text='+', command= lambda: self.clicked_operator('+'), width=3)
        self.button_plus.grid(row=4, column=3)

        self.button_neg = tk.Button(root, text='+/-', command= self.clicked_neg, width=3)
        self.button_neg.grid(row=5, column=0)

        self.button0 = tk.Button(root, text='0', command= lambda: self.clicked_digit('0'), width=3)
        self.button0.grid(row=5, column=1)

        self.button_comma = tk.Button(root, text=',', command= self.clicked_comma, width=3)
        self.button_comma.grid(row=5, column=2)

        self.button_equal = tk.Button(root, text='=', command= self.clicked_equal, width=3)
        self.button_equal.grid(row=5, column=3)

    def clicked_digit(self, digit) -> None:
        new_text = self.engine.clicked_digit(digit)
        self.label.config(text=new_text)

    def clicked_operator(self, op) -> None:
        new_text = self.engine.clicked_operator(op)
        self.label.config(text=new_text)

    def clicked_delete(self) -> None:
        new_text = self.engine.clicked_delete()
        self.label.config(text=new_text)

    def cancel(self) -> None:
        new_text = self.engine.cancel()
        self.label.config(text=new_text)

    def clicked_perc(self) -> None:
        new_text = self.engine.clicked_perc()
        self.label.config(text=new_text)

    def clicked_neg(self) -> None:
        new_text = self.engine.clicked_neg()
        self.label.config(text=new_text)

    def clicked_comma(self) -> None:
        new_text = self.engine.clicked_comma()
        self.label.config(text=new_text)

    def clicked_equal(self) -> None:
        new_text = self.engine.clicked_equal()
        self.label.config(text=new_text)