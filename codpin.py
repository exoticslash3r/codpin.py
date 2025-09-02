#!/usr/bin/env python3
import sys
import random
import string

def generate_code(length=6, mode="digits"):
    if mode == "digits":
        chars = string.digits
    elif mode == "alnum":
        chars = string.ascii_uppercase + string.digits
    elif mode == "full":
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
    else:
        print("Unknown mode. Use: digits | alnum | full")
        sys.exit(1)

    return ''.join(random.choice(chars) for _ in range(length))

def main():
    if len(sys.argv) < 2:
        print("Usage: codpin <length> [mode]")
        print("Modes: digits (default), alnum, full")
        sys.exit(1)

    try:
        length = int(sys.argv[1])
    except ValueError:
        print("Length must be an integer.")
        sys.exit(1)

    mode = sys.argv[2] if len(sys.argv) > 2 else "digits"
    print(generate_code(length, mode))

if __name__ == "__main__":
    main()
