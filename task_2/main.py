n = int(input("Введите количество школьников: "))
k = int(input("Введите количество яблок: "))
apple_amount_for_one_student = k // n
remainder = k % n
print(f"Каждому школьнику достанется: {apple_amount_for_one_student} яблок")
print(f"В корзинке останется: {remainder} яблок")