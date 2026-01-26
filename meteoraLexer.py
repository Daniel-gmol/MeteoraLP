import re as regex
from ply import lex

# Order matters, be careful

reserved = {
    # Control flow
    "si": "IF",
    "aut": "ELSE",
    "secus": "OTHERWISE",
    "cuando": "WHEN",
    # Loops
    "mientras": "WHILE",
    "por": "FOR",
    "cada": "EACH",
    "haz": "DO",
    "hasta": "UNTIL",
    "en": "IN",
    # Models
    "modelo": "MODEL",
    "es": "IS",
    # Boolean
    "verdadero": "TRUE",
    "falso": "FALSE",
    "yy": "CONJUNCTION",
    "oo": "DISJUNCTION",
    "no": "NOT",
    # Types
    "bool": "TYPE",
    "num": "TYPE",
    "dec": "TYPE",
    "texto": "TYPE",
    # Misc
    # TODO: "de": "OF",
}

tokens = [
    # Comments
    "COMMENT",
    # Values
    "STRING",
    "FLOAT",
    "INT",
    # Identifiers
    "ID",
    # Boolean
    "NOT",
    "EQUAL",
    "NOT_EQUAL",
    "LESS_THAN",
    "LESS_EQUAL",
    "GREATER_THAN",
    "GREATER_EQUAL",
    # Logic
    "CONJUNCTION",
    "DISJUNCTION",
    # Operators
    "PLUS",
    "MINUS",
    "TIMES",
    "DIVIDE",
    "MOD",
    # Misc
    "HINT",
    "ARROW",
    "INDENT",
    "DEDENT",
    "NEWLINE",
]

tokens = list(set(tokens) | set(reserved.values()))


# Order matters


# Reg exp - action code
def t_COMMENT(t):
    r"--.*"
    pass


def t_STRING(t):
    r'"(?:[^"\\\n]|\\.)*"'
    return t


def t_FLOAT(t):
    r"\d+(?:_\d+)*\.\d+(?:_\d+)*(?:[eE][+-]?\d+(?:_\d+)*)?|\d+(?:_\d+)*(?:[eE][+-]?\d+(?:_\d+)*)"
    t.value = t.value.replace("_", "")
    return t


def t_INT(t):
    r"\d+(?:_\d+)*"
    t.value = t.value.replace("_", "")
    return t


def t_ID(t):
    r"[^\W\d]\w*"
    key = t.value.lower()
    t.type = reserved.get(key, "ID")  # Check for reserved words
    return t


# Reg exp - simple tokens
t_HINT = r"\.\."
t_ARROW = r"->"

t_NOT_EQUAL = r"!="
t_LESS_EQUAL = r"<="
t_GREATER_EQUAL = r">="

t_CONJUNCTION = r"∧|&&"
t_DISJUNCTION = r"∨|\|\|"

t_NOT = r"!"
t_EQUAL = r"="
t_LESS_THAN = r"<"
t_GREATER_THAN = r">"

t_PLUS = r"\+"
t_MINUS = r"-"
t_TIMES = r"\*"
t_DIVIDE = r"/"
t_MOD = r"%"


literals = [
    # Parenthesis
    "(",
    ")",
    # Brackets
    "[",
    "]",
    # TODO: Braces
    # "{",
    # "}",
    # Misc
    ":",
    ",",
    # TODO: ".",
]


# Special tokens


def t_NEWLINE(t):
    r"\n+"
    t.lexer.lineno += len(t.value)
    return t


t_ignore = " \t"


# Helpers


def t_error(t):
    column = find_column(t.lexer.lexdata, t)
    print(f"Error L-{t.lineno} C-{column}: Carácter ilegal '{t.value[0]}'")
    t.lexer.skip(1)


def find_column(input, token):
    line_start = input.rfind("\n", 0, token.lexpos) + 1
    return (token.lexpos - line_start) + 1


# Build the lexer
lexer = lex.lex(reflags=regex.UNICODE | regex.VERBOSE)

if __name__ == "__main__":
    lex.runmain()
