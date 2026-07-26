class QuizBrain:
    def __init__(self, q_list):
        self.question_number = 0
        self.score = 0
        self.question_list = q_list

    def still_has_question(self):
        return self.question_number < len(self.question_list)

    def next_question(self, qlist):
        question = self.question_list[self.question_number]
        self.question_number += 1
        u_answer = input(f"Q.{self.question_number}){question.text} (True/False)\n=>").lower()
        self.check_answer(u_answer, question.answer)

    def check_answer(self, u_answer, q_answer):
        if u_answer == q_answer:
            self.score += 1
            print(f"That's right.")
        else:
            print(f"That's wrong.")
        print(f"The correct answer is {q_answer}")
        print(f"Your current score is {self.score}/{self.question_number}\n")


