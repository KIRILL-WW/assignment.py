def read_amount(text):
    clean_text = text.strip()
    if not clean_text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(clean_text)
    if amount < 1 or amount > 20:
        raise ValueError("amount must be from 1 to 20")
    return amount


def sell(stock, flower, amount):
    available = stock[flower]
    if amount > available:
        raise ValueError(f"only {available} left")
    stock[flower] = available - amount

def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'flower: amount'")
    flower = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, flower, amount)
    
    sale_record = (flower, amount)
    return sale_record

stock = {"rose": 12, "tulip": 8, "lily": 6, "daisy": 10}
sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    
    try:
        sale_record = handle_line(stock, line)
        flower, amount = sale_record
        sold[flower] = sold.get(flower, 0) + amount
        accepted += 1
        print(f"{line} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown flower {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    best_flower = ""
    best_amount = 0
    for flower, amount in sold.items():
        print(f"{flower}: {amount}")
        if amount > best_amount:
            best_amount = amount
            best_flower = flower
    print(f"Best seller: {best_flower} ({best_amount} flowers)")

out_of_stock = [flower for flower, count in stock.items() if count == 0]
if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")

