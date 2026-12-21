import csv
from csv import DictReader

with open("Animaldata.csv", 'r') as f:

    dict_reader = DictReader(f)

    animaldata = list(dict_reader)

def suitability(animal):
    payoff = float(animal.get("meat"))
    risk = (1.5 * float(animal.get("size"))) + (float(animal.get("speed")) * float(animal.get("stamina"))) #temporary algorithm, just to test.
    return payoff - risk

animal_scores = {}
for prey in animaldata:
    name = prey.get("name")
    score = suitability(prey)
    animal_scores[name] = score


swipes = []



for name, score in sorted(animal_scores.items(), key=lambda item: item[1], reverse = True):

    print(name + ": " + str(round(score)) + " - Do you want to eat this animal? y/n")

    while True:
        swipe_answer = input()
        if swipe_answer == "y" or swipe_answer == "n":
            break
        print("Only y or n please")

    swipes.append({"animal": name, "swipeanswer": swipe_answer}) 

with open("swipes.csv", "w", newline = '' ) as cvsfile:
    fieldsnames = ["animal", "swipeanswer"]
    writer = csv.DictWriter(cvsfile, fieldnames=fieldsnames)
    writer.writeheader()
    writer.writerows(swipes)

    
    