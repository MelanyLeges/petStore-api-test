import sys
from behave.__main__ import main as behave_main

if __name__ == '__main__':
    sys.argv.append("features/encontrar_pet.feature")

    sys.exit(behave_main())

