questions=[]
def load_questions():
    file=open("Quiz.txt","r")
    for i in file:
        line=i.strip().split(",")
        q=line[0]
        o=line[1:5]
        a=line[5]
        questions.append((q,o,a))
load_questions()
print(questions)
