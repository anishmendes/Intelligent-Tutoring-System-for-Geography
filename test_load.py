from owlready2 import get_ontology
onto = get_ontology("geography_quiz.owl").load()
print("Classes:", [c.__name__ for c in onto.classes()])
print("Questions:", len(list(onto.Question.instances())))