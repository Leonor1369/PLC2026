from ply import lex

tokens = ("START_TAG", "END_TAG", "TEXT")

def t_START_TAG(t):
    r'<[a-zA-Z_]\w*>'
    #t.lexer.tags += 1
    t.lexer.tags.append(t.value[1:-1])
    return t

def t_END_TAG(t):
    r'</[a-zA-Z_]\w*>'
    if not t.lexer.tags:
        print(f"Unmtched closing tag ")
    prev = t.lexer.tags.pop()
    if prev != t.value[2:-1]:
        print ("Unmatching closing tag'{t.value}' in line {t.lineno}")
    return t

def t_eof(t):
    if t.lexer.tags:
        print(f"Open tags at end: {t.lexer.tags}")

t_TEXT= r"[^<]+"
t_ignore = " \t"

def t_error(t):
    print(f"Illegal character'{t.value[0]}' in line {t.lineno}")
    t.lexer.skip(1)


def t_newline(t):
    r'\n'
    t.lexer.lineno +=1

exemplo= """
<students>
    <student>
        <name>Leonor Sousa, !</name>
        <number>201905123</number>
        <age>20</age>
    </student>
    <student>
            <name>Diana</name>
            <number>223</number>
            <age>21</age>
    </student>
</students>"""


lexer = lex.lex()
lexer.input(exemplo)
lexer.tags = []
while tok := lexer.token():
    print(tok)