"""Command line entry point: python -m minicalc add 2 3"""

import sys

from . import add, subtract, multiply, divide

COMMANDS = {"add": add, "subtract": subtract, "multiply": multiply, "divide": divide}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 3 or argv[0] not in COMMANDS:
        print("usage: python -m minicalc {%s} A B" % ",".join(COMMANDS))
        return 2
    op, a, b = argv
    print(COMMANDS[op](float(a), float(b)))
    return 0


if __name__ == "__main__":
    sys.exit(main())