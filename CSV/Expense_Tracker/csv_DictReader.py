import csv
total=0
a=[]
with open('expenses.csv',) as f:
    reader = csv.DictReader(f)
    for row in reader:
        item = row['item']
        category=row['category']
        amount = row['amount']
        if category == 'Food':
            total+=int(amount)
            a.append([item,category,amount])
    for row in a:
        print(row)
    print('The total amount is : ',total)

with open('food_expenses.csv', 'w',newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['item','category','amount'])
    writer.writerows(a)