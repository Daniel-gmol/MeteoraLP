# Lexing

import re as regex
from ply import lex

# Reserved words
reserved = {
    'si': 'IF',
    'si_no': 'ELSE',
    'mientras': 'WHILE',
    'inicio': 'START',
    'fin': 'END',
}

# List of token for operators.
tokens = [
    'COMMENT',
    'BOOL',
    'INT',
    'FLOAT',
    'STRING',
    'LIST',
    'ASSIGN',
    'PLUS',
    'MINUS',
    'TIMES',
    'DIVIDE',
    'POW',
    'EQUALS',
    'NOT_EQUALS',
    'LESS_THAN',
    'GREATER_THAN',
    'LESS_EQUAL',
    'GREATER_EQUAL',
    'LPAREN',
    'RPAREN',
    'INT_DECLARATION',
    'STR_DECLARATION',
    'BOOL_DECLARATION',
    'FLOAT_DECLARATION',
    'LIST_DECLARATION',
    'MODIFICATION_DECLARATION',
    'ID',  # reserved keywords
    'COLON',
    'LBRACE',
    'RBRACE',
    'SEMICOLON',
    'FUNCNAME',  # reserved function names
]

tokens = tokens + list(reserved.values())

# Regular expression rules for simple tokens
t_ASSIGN = r'='
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_POW = r'\^'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_EQUALS = r'=='
t_NOT_EQUALS = r'!='
t_LESS_THAN = r'<'
t_GREATER_THAN = r'>'
t_LESS_EQUAL = r'<='
t_GREATER_EQUAL = r'>='
t_COLON = r':'
t_LBRACE = r'\{'
t_RBRACE = r'\}'
t_SEMICOLON = r';'


# A regular expression rules with possible action code
def t_COMMENT(t):
  r'Comentario:.*'  # Comments are one-line and are not shown in the tokens
  pass


def t_INT_DECLARATION(t):
  r'número'
  return t


def t_STR_DECLARATION(t):
  r'palabra'
  return t


def t_BOOL_DECLARATION(t):
  r'booleano'
  return t


def t_FLOAT_DECLARATION(t):
  r'decimal'
  return t


def t_LIST_DECLARATION(t):
  r'lista'
  return t


def t_MODIFICATION_DECLARATION(t):
  r'modificación'
  return t


def t_FUNCNAME(t):
  r'muestra|entrada'  # Check function name
  return t


def t_BOOL(t):
  r'verdadero|falso'
  t.value = str(t.value)
  return t


def t_LIST(t):
  r'\[((\d+(\.\d+)?|verdadero|falso|\".*?\")(,[\s]*(\d+(\.\d+)?|verdadero|falso|\".*?\"))*)?\]'
  t.value = str(t.value)
  return t


def t_ID(t):
  r'[a-zA-Z_][a-zA-Z_0-9]*'
  t.type = reserved.get(t.value, 'ID')  # Check for reserved words
  return t


def t_FLOAT(t):
  r'\d+\.\d+'
  t.value = float(t.value)
  return t


def t_INT(t):
  r'\d+'
  t.value = int(t.value)
  return t


def t_STRING(t):
  r'"[^"]*"'
  t.value = str(t.value)  # to STRING
  return t


# Ttrack line rule
def t_NEWLINE(t):
  r'\n+'
  t.lexer.lineno += len(t.value)


# Ignored characters spaces/tabs/
t_ignore = ' \t'


# Error handling rule
def t_error(t):
  print("Illegal character '%s'" % t.value[0])
  t.lexer.skip(1)


# Build the lexer
lexer = lex.lex(reflags=regex.UNICODE | regex.VERBOSE)
