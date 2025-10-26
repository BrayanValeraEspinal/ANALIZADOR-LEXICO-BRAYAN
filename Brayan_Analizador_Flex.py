# -*- coding: utf-8 -*-
"""
Analizador Léxico Mejorado en Python utilizando PLY y Tkinter
------------------------------------------------------------
Reconoce:
- Identificadores
- Números
- Operadores aritméticos y de comparación
- Palabras reservadas (if, else, return)
- Booleanos (true, false)
- Cadenas ("texto")
- Paréntesis, llaves, punto y coma
- Manejo de errores
"""

import tkinter as tk
from tkinter import scrolledtext
import ply.lex as lex

# ----------------------------------------------------------------------
# Palabras reservadas
# ----------------------------------------------------------------------
reserved = {
    'if': 'IF',
    'else': 'ELSE',
    'return': 'RETURN',
    'true': 'BOOLEAN',
    'false': 'BOOLEAN'
}

# ----------------------------------------------------------------------
# Lista de tokens
# ----------------------------------------------------------------------
tokens = [
    'NUMBER',
    'PLUS', 'MINUS', 'TIMES', 'DIVIDE',
    'GT', 'LT', 'GE', 'LE', 'EQ', 'NE',
    'ASSIGN', 'SEMICOLON',
    'LPAREN', 'RPAREN',
    'LBRACE', 'RBRACE',
    'STRING',
    'ID',
    'ERROR'
] + list(reserved.values())

# ----------------------------------------------------------------------
# Expresiones regulares simples
# ----------------------------------------------------------------------
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_GE = r'>='
t_LE = r'<='
t_EQ = r'=='
t_NE = r'!='
t_GT = r'>'
t_LT = r'<'
t_ASSIGN = r'='
t_SEMICOLON = r';'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACE = r'\{'
t_RBRACE = r'\}'

# ----------------------------------------------------------------------
# Identificadores y palabras reservadas
# ----------------------------------------------------------------------
def t_ID(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reserved.get(t.value, 'ID')  # Detectar palabras reservadas
    return t

# ----------------------------------------------------------------------
# Números
# ----------------------------------------------------------------------
def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

# ----------------------------------------------------------------------
# Cadenas
# ----------------------------------------------------------------------
def t_STRING(t):
    r'\"[^\"]*\"'
    return t

# ----------------------------------------------------------------------
# Ignorar espacios y tabulaciones
# ----------------------------------------------------------------------
t_ignore = ' \t'

# ----------------------------------------------------------------------
# Saltos de línea
# ----------------------------------------------------------------------
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# ----------------------------------------------------------------------
# Manejo de errores
# ----------------------------------------------------------------------
def t_error(t):
    t.value = f"Caracter ilegal '{t.value[0]}'"
    t.type = "ERROR"
    t.lexer.skip(1)
    return t

# ----------------------------------------------------------------------
# Construcción del lexer
# ----------------------------------------------------------------------
lexer = lex.lex()

# ----------------------------------------------------------------------
# Función para analizar el texto
# ----------------------------------------------------------------------
def analyze_input():
    input_text = text_input.get("1.0", tk.END)
    lexer.input(input_text)
    output = ""
    while True:
        tok = lexer.token()
        if not tok:
            break
        output += f"{tok.type:<10} | {tok.value:<15} | Línea: {tok.lineno}\n"

    # Mostrar en la salida
    text_output.config(state=tk.NORMAL)
    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, output)
    text_output.config(state=tk.DISABLED)

# ----------------------------------------------------------------------
# Interfaz gráfica
# ----------------------------------------------------------------------
root = tk.Tk()
root.title("Analizador Léxico Mejorado BRAYAN 1-20-2488")

# Entrada
frame_input = tk.LabelFrame(root, text="Entrada de Texto", padx=10, pady=10)
frame_input.pack(padx=10, pady=5, fill="both", expand=True)
text_input = scrolledtext.ScrolledText(frame_input, wrap=tk.WORD, width=60, height=10)
text_input.pack(fill="both", expand=True)

# Botón
btn_analyze = tk.Button(root, text="Analizar", command=analyze_input)
btn_analyze.pack(pady=5)

# Salida
frame_output = tk.LabelFrame(root, text="Salida del Analizador Léxico", padx=10, pady=10)
frame_output.pack(padx=10, pady=5, fill="both", expand=True)
text_output = scrolledtext.ScrolledText(frame_output, wrap=tk.WORD, width=60, height=10, state=tk.DISABLED)
text_output.pack(fill="both", expand=True)

# Ejecutar app
root.mainloop()
