class Cashier(object):
    def __init__(self, n, discount, products, prices):
        self.step = n
        self.disc = discount
        self.custcount = 0
        self.pricemap = {}
        for i in range(len(products)):
            self.pricemap[products[i]] = prices[i]

    def getBill(self, product, amount):
        self.custcount += 1
        subtotal = 0
        for i in range(len(product)):
            pid = product[i]
            qty = amount[i]
            subtotal += self.pricemap[pid] * qty

        if self.custcount % self.step == 0:
            return (subtotal * (100 - self.disc)) / 100.0
        return float(subtotal)


methods = ["Cashier", "getBill", "getBill", "getBill", "getBill", "getBill", "getBill", "getBill"]
args = [
    [3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100]],
    [[1, 2], [1, 2]],
    [[3, 7], [10, 10]],
    [[1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]],
    [[4], [10]],
    [[7, 3], [10, 10]],
    [[7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]],
    [[2, 3, 5], [5, 3, 2]],
]

ans = []
obj = None

for i in range(len(methods)):
    if methods[i] == "Cashier":
        a = args[i]
        obj = Cashier(a[0], a[1], a[2], a[3])
        ans.append(None)
    elif methods[i] == "getBill":
        a = args[i]
        ans.append(obj.getBill(a[0], a[1]))

print(ans)