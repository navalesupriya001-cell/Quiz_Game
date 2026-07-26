from question_model import Question
from data import question_data, another
from quiz_brain import QuizBrain

question_bank = []

for question in another:
    question_bank.append(Question(question["question"], question["correct_answer"]))

quiz = QuizBrain(question_bank)

while quiz.still_has_question():
    quiz.next_question(question_bank)

print(f"You've completed the quiz. \nYour final score is {quiz.score}/{quiz.question_number}")