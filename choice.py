answer = input("Какие из этих команд — функции Python?\n 1) print\n 2) cd\n 3) input\n 4) ls\n").strip()

parts = []
for p in answer.split(","):
    parts.append(p.strip())

if answer == "":
    print("нет ответа")
elif len(parts) == 2 and (
    (parts[0] == "1" and parts[1] == "3") or
    (parts[0] == "3" and parts[1] == "1")):
    print("Верно")
elif len(parts) == 1: 
    print("Неверно")
elif len(parts) == 3 and (parts[0] == "1" and parts[1] == "3" and parts[2] == "4"): 
    print("Неверно")
elif len(parts) == 2 and (parts[0] == "1" and parts[1] == "5"):
    print("нет ответа")
elif len(parts) == 3 and (parts[0] == "1" and parts[1] == "1" and parts[2] == "3"): 
    print("нет ответа")
elif len(parts) == 3 and (parts[0] == "1" and parts[1] == "" and parts[2] == "3"): 
    print("нет ответа")
else:
    print("Неверно")