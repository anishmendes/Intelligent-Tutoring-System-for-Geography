from owlready2 import get_ontology
import random

def load_quiz_data(owl_file):
    onto = get_ontology(owl_file).load()
    questions = []
    for q in onto.Question.instances():
        country = None
        for c in onto.Country.instances():
            if c.hasCapital and q.correctAnswer[0] == c.hasCapital[0].name.replace("_", " "):
                country = c
                break
        if country:
            all_options = [q.correctAnswer[0]] + q.incorrectAnswer
            random.shuffle(all_options)
            correct_idx = all_options.index(q.correctAnswer[0])
            questions.append({
                'question': f"What is the capital of {country.name.replace('_', ' ')}?",
                'options': all_options,
                'correct_idx': correct_idx,
                'difficulty': q.difficulty[0],
                'country': country.name.replace('_', ' ')
            })
    random.shuffle(questions)
    return questions[:10]