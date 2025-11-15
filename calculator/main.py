import sys
from pkg.calculator import Calculator
from pkg.render import format_json_output


def main():
    calculator = Calculator()
    if len(sys.argv) > 1:
        expression = sys.argv[1]
    else:
        expression = ''

    print(f'Expression: {expression}')
    try:
        result = calculator.evaluate(expression)
        print(f'Result before formatting: {result}')
        if result is not None:
            to_print = format_json_output(expression, result)
            print(to_print)
        else:
            print("Error: Expression is empty or contains only whitespace.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()