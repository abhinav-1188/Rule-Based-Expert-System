from rules import rules

class InferenceEngine:

    def __init__(self, facts):
        self.facts = facts

    def forward_chain(self):

        reasoning = []

        for rule in rules:

            matched = True

            for key, value in rule["conditions"].items():

                if self.facts.get_fact(key) != value:
                    matched = False
                    break

            if matched:
                reasoning.append(rule["name"])
                return rule["diagnosis"], reasoning

        return "Unknown Disease", reasoning