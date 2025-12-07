from owlready2 import *

onto = get_ontology("http://example.org/geography.owl")

with onto:
    class Country(Thing): pass
    class Capital(Thing): pass
    class Question(Thing): pass

    class hasCapital(ObjectProperty):
        domain = [Country]
        range = [Capital]

    class correctAnswer(DataProperty):
        domain = [Question]
        range = [str]

    class incorrectAnswer(DataProperty):
        domain = [Question]
        range = [str]

    class difficulty(DataProperty):
        domain = [Question]
        range = [int]

    # 10 Countries + Questions with 3 incorrect options each
    data = [
        ("France", "Paris", ["London", "Berlin", "Madrid"], 1),
        ("Japan", "Tokyo", ["Seoul", "Beijing", "Osaka"], 2),
        ("Brazil", "Brasilia", ["Rio de Janeiro", "Sao Paulo", "Salvador"], 2),
        ("USA", "Washington DC", ["New York", "Los Angeles", "Chicago"], 1),
        ("India", "New Delhi", ["Mumbai", "Kolkata", "Bangalore"], 2),
        ("Australia", "Canberra", ["Sydney", "Melbourne", "Brisbane"], 3),
        ("Canada", "Ottawa", ["Toronto", "Vancouver", "Montreal"], 2),
        ("Germany", "Berlin", ["Munich", "Hamburg", "Frankfurt"], 1),
        ("Mexico", "Mexico City", ["Guadalajara", "Monterrey", "Puebla"], 2),
        ("South Africa", "Pretoria", ["Cape Town", "Johannesburg", "Durban"], 3)
    ]

    for i, (c_name, cap_name, incorr, diff) in enumerate(data):
        # Country & Capital
        country = Country(c_name.replace(" ", "_"))
        capital = Capital(cap_name.replace(" ", "_"))
        country.hasCapital = [capital]

        # Question
        q = Question(f"Q{i+1}")
        q.correctAnswer = [cap_name]
        q.incorrectAnswer = incorr
        q.difficulty = [diff]

onto.save(file="geography_quiz.owl", format="rdfxml")
print("OWL generated!")