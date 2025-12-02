student ={
    "name": "Ada",
    "age" : 19,
    "scores": [50,70,80]
}

for key in student.keys():
    print(key)

for value in student.values():
    print(value)

score_increase = [score +5 for score in student["scores"]]