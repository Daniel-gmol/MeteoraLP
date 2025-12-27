# Kaled Enríquez Trejo 			       
# Fidel Morales Briones 		 	     
# Daniel Emilio Molina García 		   


'''

This is the main execution file for the project.
It will read the code from the input file, and will execute the lexical and syntactic analysis.

- meteoraLexer.py: code definition of the tokens and lexer
- meteoraParser.py: code defintion of the grammar and parsing
- parserTester.py: code test and executes the syntactic analysis
- lexerTester.py: code test and executes the lexical analysis

To execute the code you must install three libraries:
- ply:  for the modules lex and Yacc
- tabulate: for the table format
- re: for regular expressions (probably already installed by default)

Test cases with metoeraLP must be in the folder tests/

The result of running the main:
- Terminal output: validation of lexing and parsing 
- outputFile.txt: tokens recognized
- parseTree.txt: parse tree built

Additional information:

parse.out and parsetab.py are auto-generated files from Ply.yacc


'''

from lexerTester import lexicalAnalyzer
from parserTester import syntacticAnalyzer

# Read Test file
file_name = r"tests/test.txt"  # CHANGE FOR DIFFERENT TESTS
with open(file_name, 'r') as file:
  inputFile = file.read()

# Create output file output_File for tokens
outputFile = "outputFile.txt"

# Uncomment to Print Code in the language
# print('\n', inputFile, '\n')

# Lexer - Tokenizer
lexicalAnalyzer(inputFile, outputFile)
print('\n')

# Syntax Validation - Parser AST
print("Syntax is valid") if syntacticAnalyzer(inputFile) else print(
    "Syntax is not valid")
