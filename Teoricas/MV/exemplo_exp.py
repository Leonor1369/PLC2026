import ply.lex as lex
import ply.yacc as yacc

doc = """
Vamos gerar código para este exemplo tradicional:

Exp   --> Exp '+' Termo
        | Termo

Termo --> Termo '*' Fator
        | Fator

Fator --> INT
        | '(' Exp ')'
"""


# 1. Definição Léxica
tokens = ['INT']
literals = ['+', '*', '(', ')', '-', '/']

t_INT = r'\d+'
t_ignore = " \t\n"

def t_error(t):
    print(f"Léxico: Caráter ilegal {t.value[0]!r}")
    t.lexer.skip(1)

mini_lexer = lex.lex()

# 2. Definição Sintática
def p_exp_add(p):
    '''Exp : Exp '+' Termo'''
    p[0] = f"{p[1]}{p[3]}ADD\n"

def p_exp_sub(p):
    '''Exp : Exp '-' Termo'''
    p[0] = f"{p[1]}{p[3]}SUB\n"

def p_exp_termo(p):
    '''Exp : Termo'''
    p[0] = p[1]

def p_termo_mul(p):
    '''Termo : Termo '*' Fator'''
    p[0] = f"{p[1]}{p[3]}MUL\n"

def p_termo_div(p):
    '''Termo : Termo '/' Fator'''
    p[0] =f"{p[1]}{p[3]}DIV\n"

def p_termo_fator(p):
    '''Termo : Fator'''
    p[0] = p[1]

def p_fator_int(p):
    '''Fator : INT'''
    p[0] = f"PUSHI {p[1]}\n"

def p_fator_par_exp_par(p):
    '''Fator :  '(' Exp ')' '''
    p[0] = p[2]

def p_error(p):
    print(f"Erro sintático na leitura do token {p}")

# 3. Compilação do Parser LALR(1)
mini_parser = yacc.yacc(debug=False, write_tables=False)

# 4. Teste de Execução
exemplos = ["2 + 3 * 4", "10 * 5 + 7 * 2", "100 + 200", '((15+ 25)*3) - (50/2)']
for ex in exemplos:
    res = mini_parser.parse(ex, lexer=mini_lexer)
    print(f"Avaliação de {ex!r:20} => Resultado: {res}")