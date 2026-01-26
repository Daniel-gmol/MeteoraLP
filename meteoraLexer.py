import re as regex
from ply import lex
import codecs

# Order matters, be mindful


class IndentLexer(object):
    """
    Lexer for MeteoraLP with indentation support.
    """

    # =========================================================================
    # 1. CONFIGURATION (Tokens & Reserved & Literals)
    # =========================================================================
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
        "char": "TYPE",
        "num": "TYPE",
        "dec": "TYPE",
        "texto": "TYPE",
        # Modulos
        "de": "OF",
        "usa": "USE",
    }

    tokens = [
        # Comments
        "MULTILINE_COMMENT",
        "COMMENT",
        # Values
        "CHAR",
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
        "EOF",
    ]

    tokens = list(set(tokens) | set(reserved.values()))

    literals = ["(", ")", "[", "]", ":", ",", "."]

    # =========================================================================
    # 2. Public API
    # =========================================================================
    def __init__(self):
        self.lexer = None
        self.indent_stack = [1]
        self.token_queue = []
        self.at_line_start = True
        self.line_start_pos = 0
        self.at_eof = False

    def build(self, **kwargs):
        """Builds the internal PLY lexer as per the PLY docs."""
        self.lexer = lex.lex(
            module=self, reflags=regex.UNICODE | regex.VERBOSE, **kwargs
        )

    def input(self, data):
        """
        PLY lexer shadowed method.
        Reset internal state and feed data to PLY lexer.
        Required by PLY yacc to use a custom lexer
        """
        self.lexer.input(data)
        self.lexer.lineno = 1
        self.indent_stack = [1]
        self.token_queue = []
        self.at_line_start = True
        self.line_start_pos = 0
        self.at_eof = False

    def token(self):
        """
        PLY lexer shadowed method.
        Main token generator.
        Creates synthetics INDENT and DEDENT tokens.
        """
        if self.token_queue:
            return self.token_queue.pop(0)

        t = self.lexer.token()

        if not t:
            if len(self.indent_stack) > 1:
                self.indent_stack.pop()
                return self._create_token(
                    "DEDENT", self.lexer.lineno, self.lexer.lexpos
                )

            if not self.at_eof:
                self.at_eof = True
                return self._create_token("EOF", self.lexer.lineno, self.lexer.lexpos)

            return None

        if t.type == "NEWLINE":
            self.at_line_start = True
            self.line_start_pos = t.lexpos + len(t.value)
            return t

        if self.at_line_start:
            self.at_line_start = False

            current_indent = (t.lexpos - self.line_start_pos) + 1
            prev_indent = self.indent_stack[-1]

            if current_indent > prev_indent:
                self.token_queue.append(t)
                self.indent_stack.append(current_indent)
                return self._create_token("INDENT", t.lineno, t.lexpos)

            elif current_indent < prev_indent:
                self.token_queue.append(t)
                while current_indent < self.indent_stack[-1]:
                    self.indent_stack.pop()
                    self.token_queue.insert(
                        0, self._create_token("DEDENT", t.lineno, t.lexpos)
                    )

                if current_indent != self.indent_stack[-1]:
                    raise Exception(f"Error de identación en línea: {t.lineno}")

                return self.token_queue.pop(0)
        return t

    def tokenize(self):
        while True:
            t = self.token()
            if not t:
                break
            yield t

    def test(self, data):
        self.input(data)
        while True:
            t = self.token()
            if not t:
                break
            print(t)

    # =========================================================================
    # 3. Private API
    # =========================================================================

    def _find_column(self, input, token):
        """
        Finds relative column of token by searching last newline.
        Searches in reverse from the token to the begining of the input data.
        """
        line_start = input.rfind("\n", 0, token.lexpos) + 1
        return (token.lexpos - line_start) + 1

    def _create_token(self, type, lineno, lexpos, value=None):
        tok = lex.LexToken()
        tok.type = type
        tok.value = value
        tok.lineno = lineno
        tok.lexpos = lexpos
        return tok

    def _unescape(self, s):
        return codecs.decode(s, "unicode_escape")

    # =========================================================================
    # 4. REGEX RULES
    # =========================================================================
    def t_MULTILINE_COMMENT(self, t):
        r"\|\\(?:.|\n)*?\\\|"
        t.lexer.lineno += t.value.count("\n")
        pass

    def t_COMMENT(self, t):
        r"--.*"
        pass

    def t_CHAR(self, t):
        r"'(?:[^'\\\n]|\\.)'"
        t.value = self._unescape(t.value[1:-1])
        return t

    def t_STRING(self, t):
        r"`(?:[^`\\]|\\.)*`|\"(?:[^\"\\\n]|\\.)*\""
        t.lexer.lineno += t.value.count("\n")
        t.value = self._unescape(t.value[1:-1])
        return t

    def t_FLOAT(self, t):
        r"\d+(?:_\d+)*\.\d+(?:_\d+)*(?:[eE][+-]?\d+(?:_\d+)*)?|\d+(?:_\d+)*(?:[eE][+-]?\d+(?:_\d+)*)"
        t.value = t.value.replace("_", "")
        return t

    def t_INT(self, t):
        r"\d+(?:_\d+)*"
        t.value = t.value.replace("_", "")
        return t

    def t_ID(self, t):
        r"[^\W\d]\w*"
        key = t.value.lower()
        t.type = self.reserved.get(key, "ID")  # Check for reserved words
        return t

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

    # =========================================================================
    # 5. Special tokens
    # =========================================================================
    def t_NEWLINE(self, t):
        r"\n+"
        t.lexer.lineno += len(t.value)
        return t

    t_ignore = " \t"

    # =========================================================================
    # 6. Helpers
    # =========================================================================
    def t_error(self, t):
        """ """
        column = self._find_column(t.lexer.lexdata, t)
        print(f"Error L-{t.lineno} C-{column}: Carácter ilegal '{t.value[0]}'")
        t.lexer.skip(1)


if __name__ == "__main__":
    import sys

    mylex = IndentLexer()
    mylex.build()

    # Receive code from stdin, file or file redirect
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            data = f.read()
    else:
        data = sys.stdin.read()

    mylex.test(data)
