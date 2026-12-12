def count_passed(scores):
    passed = 0
    for s in scores:
        if s >= 60:
            passed = passed + 1
    return passed

def pass_rate(scores):
    return count_passed(scores) / len(scores) * 100

scores = [59, 60, 75, 90]
print("及格人数：", count_passed(scores))
print("及格率：", pass_rate(scores), "%")