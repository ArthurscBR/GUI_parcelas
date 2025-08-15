import tkinter as tk
from tkinter import messagebox

def qtd_parcelas(valor: float): 
    qtd = 0 
    if valor <= 50:
        qtd = 1
    else:
        for i in range(6,1,-1):
            if valor/i>=50:
                qtd = i
                break
    return qtd

def calcular():
    try:
        produto = float(input_value.get())
        parcelas = qtd_parcelas(produto)
        valor = produto/parcelas
        if parcelas>1:
            message = f'Podemos parcelar em até {parcelas} vezes de R${valor:.2f} !'
        else: 
            message = 'O produto só pode ser comprado a vista'
        
        messagebox.showinfo('Resultado', message)
    except:
        messagebox.showinfo('Error', 'O valor digitado é inválido')

window = tk.Tk()
window.title('Automação parcelas')
window.geometry('400x200')

label= tk.Label(window, text = 'Digite o valor do produto')
label.pack(pady=5)

input_value = tk.Entry(window) 
input_value.pack(pady=5)

button = tk.Button(window, text='Enviar', command=calcular)
button.pack(pady=10)

window.mainloop()


