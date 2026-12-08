def average(scores):
    if len(scores) == 0:
        return 0
    total = 0
    for s in scores:
        total = total + s
    return total / len(scores)

class_a = [90, 85, 77]
class_b = []

print("A班平均分：", average(class_a))
print("B班平均分：", average(class_b))