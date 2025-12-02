score ={
    "Amina": 40,
    "Dayo" : 55,
    "Chioma" : 75,
    "Bola" : 49
}
pass_score = {student: score for student, score in score.items() if score >= 50}

print(pass_score)