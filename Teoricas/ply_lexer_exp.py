from ply import lex

tokens = ( "ADD", "SUB", "MUL", "DIV", "INT", "EQ", "LET", "VAR")

t_ADD = r'\+'
t_SUB = r'-'
t_MUL = r'\*'
t_DIV = r'/'


def t_INT(t):
    r'\d+'
    t.value = int(t.value)
    return t

t_EQ = r'='

def t_LET(t):
    r'let'
    return t

def t_VAR(t):
    r'[a-zA-Z_]\w*'
    return t

t_ignore = ' \t\n'

def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

lexer = lex.lex()
ex= "20303 - 2323 + 2323 * 2323 / 2323 ? 5678"

ex2= """ let n = 10
let x = 20
n*x + 20"""

lexer.input(ex2)


for tok in lexer:
    print(tok)



