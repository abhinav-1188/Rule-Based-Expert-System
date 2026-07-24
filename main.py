from facts import Facts
from inference import InferenceEngine


def ask(question):

    while True:

        answer = input(question + " (yes/no or value): ").lower()

        if answer != "":
            return answer


facts = Facts()

print("========== Stomach Ache Expert System ==========\n")

facts.add_fact("fever", ask("Do you have fever?"))
facts.add_fact("vomiting", ask("Do you have vomiting?"))
facts.add_fact("diarrhea", ask("Do you have diarrhea?"))
facts.add_fact("burning", ask("Do you feel burning sensation?"))
facts.add_fact("pain_after_food", ask("Pain after eating?"))
facts.add_fact("nausea", ask("Do you have nausea?"))
facts.add_fact("stomach_cramps", ask("Do you have stomach cramps?"))
facts.add_fact("hard_stool", ask("Hard stool?"))
facts.add_fact("bloating", ask("Bloating?"))

print("\nPain Location Options")
print("upper")
print("lower")
print("lower_right")

facts.add_fact(
"pain_location",
input("Enter pain location: ").lower()
)

facts.show_facts()

engine = InferenceEngine(facts)

diagnosis, reasoning = engine.forward_chain()

print("\nDiagnosis:", diagnosis)

print("\nReasoning Path")

if reasoning:

    for step in reasoning:

        print("Matched Rule:", step)

else:

    print("No rule matched.")