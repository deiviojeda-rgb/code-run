import sys

def main():
    numers = sys.stdin.readline().split()
    a = int(numers[0])
    b = int(numers[1])
    c = int(numers[2])

    num_order = sorted([a, b, c])
    medium = num_order[1]

    print(medium)

if __name__ == '__main__':
    main()