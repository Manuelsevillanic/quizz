from quiz_brain import Quizbrain
from data import question_data
from Question_model import Question

question_bank= []

for i in range(0, len(question_data)):

    text= question_data[i]["text"]
    answer= question_data[i]["answer"]
    question_bank.append(Question(text, answer))

asking= Quizbrain(question_bank)

while asking.still_questions():
    asking.next_question()

print(f"your score: {asking.score}")


