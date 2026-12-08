def calc_total(prices):
    total = 0
    for i in range(0, len(prices)):
        total = total + prices[i]
    return total

def apply_discount(total):
    if total > 100:
        total = total * 0.9
    return total

cart = [30, 50, 40]
total = calc_total(cart)
final = apply_discount(total)
print("原价：", total)
print("折后价：", final)