import csv
highest_sales=0
top_employee=''
total_sales=0
row_count=0
with open('sales.csv')as f:
    reader = csv.DictReader(f)
    for row in reader:
        sales=float(row['sales'])
        total_sales+=sales
        row_count+=1
        if sales>highest_sales:
            highest_sales=sales
            top_employee=row['employee']

average=total_sales/row_count
print("Average sales:", average)
print("Highest sales:", highest_sales, "by employee no:", top_employee)

with open('sales_summary.csv','w',newline='')as f:
    writer = csv.writer(f)
    writer.writerow(['metric','value'])
    writer.writerow(['The average sales is ',average])
    writer.writerow(["highest_sales by employee no "+top_employee +"" ,highest_sales])