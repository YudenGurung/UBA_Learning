import csv
with open('inventory.csv')as rf:
    reader = csv.DictReader(rf)
    with open('inventory_report.csv','w',newline='')as wf:
        writer=csv.DictWriter(wf,fieldnames=['product', 'price', 'quantity', 'status'])
        writer.writeheader()
        for row in reader:
            if int(row['quantity'])<10:
                row['status']='LOW STOCK'
            else:
                row['status']='OK'
            writer.writerow(row)

