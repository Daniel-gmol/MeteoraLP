from meteoraParser import parser


# Transforms tuple from the CFG defined, into an AST and prints into a file
def store_ast(node, file_name, indent=""):
  if isinstance(node, tuple):
    print(f"{indent}{node[0]}", file=file_name)
    for child in node[1:]:
      store_ast(child, file_name, indent + "  ")
  else:
    print(f"{indent}{node}", file=file_name)


# Reads the code, parses it based on meteoraParser.py returing the acceptance of it
def syntacticAnalyzer(inputFile: str) -> bool:
  outputFile = "parseTree.txt"

  try:
    tuple_ast = parser.parse(inputFile)
    print("Syntatic analysis complete\nParse tree written to parseTree.out ")

    with open(outputFile, 'w') as f_out:
      store_ast(tuple_ast, file_name=f_out)

    return True

  except Exception as error:
    print("Syntactic analysis complete")
    print(error)

    with open(outputFile, 'w'):
      pass  # Clears the file if no valid AST

    return False
