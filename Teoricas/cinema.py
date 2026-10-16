import doctest
import sys
import json
import re
from lexer_arithmetic import tokenize
import ply.lex as lex

tokens = ("TITLE", "STR", "YEAR", "INT", "CAST", "GENRES", "SEMICOLON", "PO", "PC", "ASPAS", "PRO", "PRC", "PCO", "PCC", "COMMA")



with open("cinema.json", "r") as f:
  db = f.read()

def tokenize_json(text):
  """
  >>> tokenize_json(db)[0]
  ('[', '[', 1, 0)

  >>> tokenize_json(db)[2]
  ('STR', 'title', 2, 5)

  >>> tokenize_json(db)[8]
  ('INT', 1968, 2, 47)

  >>> tokenize_json(db)[10]
  ('STR', 'cast', 2, 53)

  >>> tokenize_json(db)[12]
  ('[', '[', 2, 61)

  >>> tokenize_json(db)[32]
  ('STR', 'year', 3, 168)
  """
  lexer = lex.lex()
  lexer.input(text)
  return [(tok.type, tok.value, tok.lineno, tok.lexpos) for tok in lexer]

doctest.run_docstring_examples(tokenize_json, globals())