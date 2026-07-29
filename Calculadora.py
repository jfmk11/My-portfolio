# Instalar ipywidgets si no está (en Colab ya está)
# !pip install ipywidgets

import ipywidgets as widgets
from IPython.display import display, clear_output

# Crear widgets
display_text = widgets.Text(value='', description='', layout=widgets.Layout(width='300px', height='50px'))
display_text.disabled = True

buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+'],
    ['C', '⌫']
]

button_widgets = []
for row in buttons:
    row_buttons = []
    for label in row:
        btn = widgets.Button(description=label, layout=widgets.Layout(width='60px', height='50px'))
        row_buttons.append(btn)
    button_widgets.append(row_buttons)

# Variable para la expresión
expression = ""

# Funciones de los botones
def on_button_click(b):
    global expression
    if b.description == '=':
        try:
            result = eval(expression)
            display_text.value = str(result)
            expression = str(result)
        except:
            display_text.value = "Error"
            expression = ""
    elif b.description == 'C':
        expression = ""
        display_text.value = ""
    elif b.description == '⌫':
        expression = expression[:-1]
        display_text.value = expression
    else:
        expression += b.description
        display_text.value = expression

# Asignar eventos
for row in button_widgets:
    for btn in row:
        btn.on_click(on_button_click)

# Mostrar la interfaz
display(display_text)
for row in button_widgets:
    box = widgets.HBox(row)
    display(box)