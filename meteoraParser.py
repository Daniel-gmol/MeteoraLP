# Parser 
import ply.yacc as yacc
from meteoraLexer import tokens


# Precedence rules for operators (REMOVES POSSIBLE AMBIGUITIES)
precedence = (('left', 'PLUS', 'MINUS'), ('left', 'TIMES', 'DIVIDE'),
              ('right', 'POW'), ('right', 'UMINUS'),
              ('nonassoc', 'LESS_THAN', 'GREATER_THAN', 'LESS_EQUAL',
               'GREATER_EQUAL', 'EQUALS', 'NOT_EQUALS'))


# Grammar rules
# Starting symbol
def p_program(p):
  '''program : START statement_list END'''  # Start of the program
  p[0] = ('program-start', p[2])


def p_statement_list(p):
  '''statement_list : empty
                    | statement_list statement'''  # Empty or Several Statements
  if len(p) <= 2:
    p[0] = ('end')
  else:
    p[0] = ('statement_list', p[1], p[2])


def p_statement(p):
  '''statement : declaration SEMICOLON
               | expression SEMICOLON''' # stm-> Declaration or Expression
  p[0] = ('[]', p[1])


def p_statement_funcall(p):
  '''statement : FUNCNAME LPAREN expression RPAREN SEMICOLON'''  # Function call Syntax
  p[0] = ('funcall', p[1], p[3])


def p_statement_loop(p):
  'statement : WHILE condition statement_block'  # While loop syntax
  p[0] = ('loop', p[1], p[2], p[3])


def p_statement_if(p):
  '''statement : IF condition statement_block
               | IF condition statement_block ELSE statement_block'''  # If-else Syntax
  if len(p) <= 4:
    p[0] = ('if', p[2], p[3])
  else:
    p[0] = ('if-else', p[2], p[3], p[5])


def p_statement_block(p):
  '''statement_block : LBRACE statement_list RBRACE'''  # Several satatemnts inside block
  p[0] = ('statement-block', p[2])


def p_condition(p):
  'condition : expression_comparison'  # Condition syntax for while and if-else
  p[0] = ('conditions', p[1])


def p_declaration(p):
  '''declaration : INT_DECLARATION COLON ID ASSIGN INT
                 | STR_DECLARATION COLON ID ASSIGN STRING
                 | BOOL_DECLARATION COLON ID ASSIGN BOOL
                 | FLOAT_DECLARATION COLON ID ASSIGN FLOAT
                 | LIST_DECLARATION COLON ID ASSIGN LIST
                 | MODIFICATION_DECLARATION COLON ID ASSIGN expression'''  # variable definition/declaration
  p[0] = ('assigment', p[1], p[3], p[2], p[4])


def p_expression_binop(p):
  '''expression : expression_arithmetic
                | expression_comparison'''  # Binary Operataion Expressions
  p[0] = ('binary-expression', p[1])


def p_expression_arithmetic(p):
  '''expression_arithmetic : expression PLUS expression
                           | expression MINUS expression
                           | expression TIMES expression
                           | expression DIVIDE expression
                           | expression POW expression'''  # Arithmetics
  p[0] = ('arithmetic-expression', p[2], p[1], p[3])


def p_expression_comparison(p):
  '''expression_comparison : expression LESS_THAN expression
                           | expression GREATER_THAN expression
                           | expression LESS_EQUAL expression
                           | expression GREATER_EQUAL expression
                           | expression EQUALS expression
                           | expression NOT_EQUALS expression'''  # Comparisons
  p[0] = ('comparison-expression', p[2], p[1], p[3])


def p_expression_uminus(p):
  "expression : MINUS expression %prec UMINUS"  # Special Minus Unary Operator
  # p[0] = -p[2]
  p[0] = ('unary-expression', p[1], p[2])


def p_expression_group(p):
  "expression : LPAREN expression RPAREN"  # Grouping
  p[0] = ('group-expression', p[2])


def p_expression_list(p):
  "expression : LIST"  # Terminal List
  p[0] = ('list-expression', p[1])


def p_expression_int(p):
  "expression : INT"  # Terminal Int
  p[0] = ('int-expression', p[1])


def p_expression_float(p):
  "expression : FLOAT"  # Terminal Float
  p[0] = ('float-expression', p[1])


def p_expression_string(p):
  "expression : STRING"  # Terminal String
  p[0] = ('string-expression', p[1])


def p_expression_bool(p):
  "expression : BOOL"  # Terminal List
  p[0] = ('bool-expression', p[1])


def p_expression_name(p):
  "expression : ID"  # Terminal Identifier (ID)
  try:
    p[0] = ('identifier', p[1])
  except LookupError:
    p[0] = ('identifier', p[1])


def p_empty(p):
  'empty :'  # Empty rule
  pass


def p_error(p):
  # Errors
  if p:
    raise Exception(f"Syntax error: unexpected token {p.value}")
  else:
    raise Exception("Syntax error: at EOF")


parser = yacc.yacc()
