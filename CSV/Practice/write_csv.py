import csv

students = [
    ['Alice',20,88],
    ['Bob',22,74]
]

with open('output.csv','w',newline="")as f:
    writer = csv.writer(f)
    writer.writerow(['name','age','score'])
    writer.writerows(students)