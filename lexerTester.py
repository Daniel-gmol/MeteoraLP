import os
import glob
from tabulate import tabulate
from meteoraLexer import lexer


# Function to run the lexer on a single file or string
def analyze_file(input_path: str, output_path: str = None) -> bool:
    print(f"Testing {input_path}...", end=" ")

    try:
        with open(input_path, "r", encoding="utf-8") as f:
            data = f.read()

        lexer.lineno = 1  # TODO: Move to class to avoid global state
        lexer.lexpos = 0  # same as above
        lexer.input(data)
        tokens = []

        while True:
            t = lexer.token()
            if not t:
                break
            tokens.append([t.type, t.value, t.lineno, t.lexpos])

        # If output path is provided, save the detailed token table
        if output_path:
            token_table = tabulate(
                tokens, headers=["Type", "Value", "Line", "Pos"], tablefmt="grid"
            )
            with open(output_path, "w", encoding="utf-8") as f_out:
                f_out.write(token_table)

        print("✓ PASS")
        return True

    except Exception as e:
        print(f"✗ FAIL: {e}")
        return False


# Function to run all tests in the 'tests/' directory
def run_all_tests():
    test_files = glob.glob("tests/*.txt")
    if not test_files:
        print("No tests found in tests/ directory.")
        return

    print(f"Found {len(test_files)} tests.")
    print("-" * 40)

    passed = 0
    failed = 0

    for test_file in test_files:
        # Create a corresponding output file for reference
        basename = os.path.basename(test_file)
        name_without_ext = os.path.splitext(basename)[0]
        output_file = f"tests/results_{name_without_ext}.log"

        if analyze_file(test_file, output_file):
            passed += 1
        else:
            failed += 1

    print("-" * 40)
    print(f"Test Summary: {passed} Passed, {failed} Failed")


if __name__ == "__main__":
    run_all_tests()
