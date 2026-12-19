class SecurityBrain:
    def __init__(self, incident_list):
        self.incident_number = 0
        self.incident_list = incident_list
        self.score = 0
        self.lives = 3
        self.incorrect_incidents = []

    def still_has_incidents(self):
        if self.incident_number < len(self.incident_list) and self.lives >= 1:
            return True
        else:
            return False

    def next_incident(self):
        current_incident = self.incident_list[self.incident_number]
        self.incident_number += 1

        print(f"Incident {self.incident_number}: {current_incident.category}")
        print(current_incident.description)

        user_answer = input("Severity (Low/Medium/High): ").strip()

        while user_answer.lower() not in ["low", "medium", "high"]:
            user_answer = input("Invalid input! Try again: ").strip()

        self.check_answer(user_answer, current_incident.severity)

    def check_answer(self, user_answer, correct_answer):
        if user_answer.lower() == correct_answer.lower():
            self.score += 1
            print("Correct classification!")
        else:
            self.lives -= 1
            self.incorrect_incidents.append(self.incident_list[self.incident_number - 1])
            print("Incorrect classification!")

        print(f"The correct answer was: {correct_answer}.")
        print(f"Your current score is: {self.score}/{self.incident_number}")
        print(f"Remaining lives: {self.lives}\n")

    def get_accuracy(self):
        if self.incident_number == 0:
            return 0

        return (self.score / self.incident_number) * 100

    def get_rank(self):
        accuracy = self.get_accuracy()

        if accuracy >= 90:
            return "Senior SOC Analyst"
        elif accuracy >= 75:
            return "SOC Analyst"
        elif accuracy >= 50:
            return "Junior SOC Analyst"
        elif accuracy >= 25:
            return "Security Trainee"
        else:
            return "Intern"