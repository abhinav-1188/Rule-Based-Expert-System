class Facts:
    def __init__(self):
        self.data = {}

    def add_fact(self, key, value):
        self.data[key] = value

    def get_fact(self, key):
        return self.data.get(key, None)

    def show_facts(self):
        print("\nCollected Symptoms:")
        for key, value in self.data.items():
            print(f"{key}: {value}")