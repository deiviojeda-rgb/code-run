import sys

def main():
    jewels = sys.stdin.readline().strip()
    stone = sys.stdin.readline().strip()

    count = 0
    for i in stone:
        if i in jewels:
            count = count + 1
    print(count)

if __name__ == '__main__':
    main()