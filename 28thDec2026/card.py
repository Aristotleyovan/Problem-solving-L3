"""
You are building a cart page for your website. The website sells (10 marks)
Mug - M - 500 INR Per piece
Jeans - J - 3000 INR Per piece
T shirt - T - 1500 INR Per piece
Pen - P - 10 INR Per piece

You need to calculate the total price of the cart based on the sample Input and output as items
are added on the cart
Sample Input [“M 3”, “J 1”, “T 2”]
Output
7500 INR

Explanation
Sample Input
The first line indicates the number of lines of the input
The next time indicates the items and space with price

"""
card=["M 3", "J 1", "T 2"]
def prices_get(code):
    if code=="M":
        return 500
    if code=="J":
        return 3000
    if code=="T":
        return 1500
    if code=="P":
        return 10

    
total = 0

for i in range(len(card)):
    code, qty = card[i].split()
    qty = int(qty)

    prices = prices_get(code)
    sum_prices = qty * prices
    total = total + sum_prices
print(total)    
 
