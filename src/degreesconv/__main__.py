import sys
from .converter import f2c, c2f


def print_help():
    print("Available commands:")
    print("  c2f -- Convert from celsius to fahrenheit")
    print("  f2c -- Convert from fahrenheit to celsius")


def print_command_help(command):
    if command == "c2f":
        print("Usage: degreesconv c2f <num1> <num2> ...")
        print("Example: degreesconv c2f 0 100")
    elif command == "f2c":
        print("Usage: degreesconv f2c <num1> <num2> ...")
        print("Example: degreesconv f2c 32 212")


def main():

    if len(sys.argv) < 2:
        print_help()
        return
    
    command = sys.argv[1]

    if command not in ["c2f", "f2c"]:
        print_help()
        return
    
    if len(sys.argv) == 2:
        print_command_help(command)
        return
    
    params = sys.argv[2:]

    for param in params:
        try:
            value = float(param)
            if command == "c2f":
                result = c2f(value)
                print(f"{value} C = {result:.2f} F")
            elif command == 'f2c':
                result = f2c(value)
                print(f"{value} F = {result:.2f} C")
        
        except ValueError:
            print(f"Error: '{param}' is not a valid number")


if __name__ == '__main__':
    main()