score1 = float(input('Enter quiz score: '))
score2 = float(input('Enter mid-tuem score: '))
score3 = float(input('Enter finale score: '))

total = score1 + score2 + score3

avg = total / 3
grade = ""

if(avg>=90):
    grade="A"
elif(avg >=70 and avg <90):
    grade="B"
elif(avg >= 50 and avg <70):
    grade="C"
else:
    grade="F"
print('======= RESULT =======')

print(f"Quiz = {score1}")
print(f"Mid-turm = {score2}")
print(f"Final = {score3}")
print(f"Grade = {grade}")
