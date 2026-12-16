import csv
c=0
a=[]
with open('marks.csv')as f:
    reader=csv.DictReader(f)

    for row in reader:
        name = row['name']
        subject = row['subject']
        marks = row['marks']
        if int(marks)>70:
            a.append([name,subject,marks])
        
            
with open('passed.csv','w',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['name','subject','marks'])
    writer.writerows(a)

                