import random
x=random.randint(1,15)
print("Я загадал число от 1 до 15. Угадай, чертяка")
while True:
	guess=int(input("Твой вариант:"))
	if guess == x:
		print("Ну угадал-угадал")
		break
	elif guess<x:
		print("Поболя все жеLOL")
	else:
			print("Дохуя")
input("для выхода - пни меня")
