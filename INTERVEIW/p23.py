marks = {
    "Ullas": 85,
    "Rahul": 72,
    "Anu": 91,
    "Raj": 80
}
highest_mark = 0
stu_name = ""
for name , mark in marks.items():
    if mark > highest_mark:
        highest_mark = mark
        stu_name = name
    
print(stu_name , highest_mark)
    
        

