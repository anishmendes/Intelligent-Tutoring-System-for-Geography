class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.current = 0
        self.score = 0
        self.total = len(questions)
        self.user_answers = []  # Track for review

    def get_current_question(self):
        if self.current < self.total:
            return self.questions[self.current]
        return None

    def submit_answer(self, selected_idx):
        q = self.questions[self.current]
        if selected_idx == q['correct_idx']:
            self.score += 1
            self.user_answers.append((q['country'], q['options'][selected_idx], True))
        else:
            self.user_answers.append((q['country'], q['options'][selected_idx], False))
        self.current += 1

    def get_feedback(self):
        pct = self.score / self.total
        if pct < 0.5:
            return "Keep practicing! Focus on easy questions first."
        elif pct < 0.8:
            return "Good effort—review mistakes for better scores."
        return "Outstanding! Advanced topics next time."

    def is_complete(self):
        return self.current >= self.total

    def get_score(self):
        return f"{self.score}/{self.total}"