from incident_model import Incident
from data import incident_data
from security_brain import SecurityBrain
import random

incident_bank = []  # List for incident objects.

for x in incident_data:
    event_description = x["description"]
    event_severity = x["severity"]
    event_category = x["category"]
    new_incident = Incident(event_description, event_severity, event_category)
    incident_bank.append(new_incident)

random.shuffle(incident_bank)

security = SecurityBrain(incident_bank)

print("Welcome, SOC Analyst! You have 3 lives.\n")

while security.still_has_incidents():
    security.next_incident()

if security.lives == 0:
    print("Game Over!")
else:
    print("Mission completed!")

print(f"Your final score is: {security.score}/{security.incident_number}")
print(f"Remaining lives: {security.lives}")
print(f"Accuracy: {security.get_accuracy():.1f}%")
print(f"Rank: {security.get_rank()}")

if len(security.incorrect_incidents) > 0:
    print("\nIncorrectly classified incidents:")

    for incident in security.incorrect_incidents:
        print(f"{incident.description} - Correct answer: {incident.severity}")