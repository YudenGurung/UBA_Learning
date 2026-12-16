import csv

with open('students.csv') as f:
    reader=csv.DictReader(f)

    for row in reader:
        name = row['name'] 
        score = row['score']
        print(name,score)