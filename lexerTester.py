from tabulate import tabulate
from meteoraLexer import lexer


# Reads the code and tokenizes it based on meteoraLexer.py
def lexicalAnalyzer(inputFile: str, outputFile: str) -> None:
  lexer.input(inputFile)  # Lexer object to tokenize the code

  with open(outputFile, 'w') as f_out:  # File to save the output tokens
    tokens = []  # temp tokens storage

    # Tokenize
    while True:
      tok = lexer.token()
      if not tok:
        break  # No more input
      tokens.append([tok.type, tok.value])

    # Store table in file
    token_table = tabulate(tokens,
                           headers=["TOKENS", "VALUE"],
                           tablefmt="grid")
    f_out.write(token_table)
  
  print("Lexical analysis complete. Tokens written to", outputFile)
