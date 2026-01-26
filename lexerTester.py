import os
import sys
import glob
import time
import timeit
from tabulate import tabulate
from meteoraLexer import IndentLexer

lexer = None


# Function to run the lexer on a single file or string
def analyze_file(
    input_path: str, output_path: str = None, verbose: bool = False
) -> bool:
    success: bool = False
    error: Exception | None = None
    real_time_start = time.perf_counter()
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            data = f.read()

        lexer.input(data)
        tokens = []

        for t in lexer.tokenize():
            tokens.append([t.type, t.value, t.lineno, t.lexpos])

        # If output path is provided, save the detailed token table
        if output_path:
            token_table = tabulate(
                tokens, headers=["Type", "Value", "Line", "Pos"], tablefmt="grid"
            )
            with open(output_path, "w", encoding="utf-8") as f_out:
                f_out.write(token_table)
        success = True

    except Exception as e:
        error = e
        success = False
    real_time_end = time.perf_counter()

    if verbose:
        basename = os.path.basename(input_path)
        name_without_ext = os.path.splitext(basename)[0]
        print(f"{'Testing ' + name_without_ext:<25}", end=" ")

        elapsed_time = (real_time_end - real_time_start) * 1000
        print(f"{elapsed_time:>5.2f} ms", end=" ")

        if success:
            print(f"{'✓ PASS':<10}")
        else:
            print(f"{'✗ FAIL':<10} {error}")

    return success


# Function to run all tests in the 'tests/' directory
def run_all_tests():
    test_files = glob.glob("tests/*.mt")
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
        output_file = f"tests-results/{name_without_ext}.log"

        if analyze_file(test_file, output_file, True):
            passed += 1
        else:
            failed += 1

    print("-" * 40)
    print(f"Test Summary: {passed} Passed, {failed} Failed")


def heavy_test():
    print("Wait...")
    time = timeit.timeit(
        lambda: analyze_file("tests/heavy.mt", "tests-results/heavy.log"),
        number=10_000,
    )
    print(f"Heavy test took {time:.2f} seconds.")


if __name__ == "__main__":
    lexer = IndentLexer()

    run_heavy = False
    is_built = False
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            if arg == "--optimize" or arg == "-o":
                lexer.build(optimize=1)
                is_built = True
            elif arg == "--heavy" or arg == "-h":
                run_heavy = True
        else:
            print("Invalid argument.")

    if not is_built:
        lexer.build()

    run_all_tests()

    if run_heavy:
        heavy_test()
