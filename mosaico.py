
import sys

def encode(s):
    # Кодируем каждый символ отдельной структурой
    ans = []
    for c in s:
        if c == '0':
            ans.append('()')
        else:
            ans.append('(())')
    return ''.join(ans)


def decode(s):
    ans = []
    balance = 0
    start = 0

    for i, c in enumerate(s):
        if c == '(':
            balance += 1
        else:
            balance -= 1

            if balance == 0:
                part = s[start:i + 1]

                if part == '()':
                    ans.append('0')
                elif part == '(())':
                    ans.append('1')

                start = i + 1

    return ''.join(ans)


def main():
    input = sys.stdin.readline
    R = int(input())
    t = int(input())

    for _ in range(t):
        s = input().strip()

        if R == 1:
            print(encode(s))
        else:
            print(decode(s))


if __name__ == "__main__":
    main()
