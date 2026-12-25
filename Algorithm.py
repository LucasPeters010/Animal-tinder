import csv
from csv import DictReader

with open("Animaldata1.csv", 'r') as f:

    dict_reader = DictReader(f)

    animaldata = list(dict_reader)

for animal in animaldata:
    for column in ["weight", "speed", "stamina", "defense", "toughness"]:
        animal[column] = float(animal[column]) #convert all the string type data to float




weights = {'size': 1.5, 'defense': 2, 'speed': 1.5, 'toughness': 1} #To be tweaked later on to improve the compatibitily problem.

def clamp(number, lowest, highest):
    if number < lowest:
        return lowest
    elif number > highest:
        return highest
    else:
        return number

def chase_skill(animal):
    return (3 * animal.get("speed") + animal.get('stamina')) / 4 #For the first x amount of time in a chase, speed is more important than stamina, we take that into account with this function.

def risk_factors(predator, prey):

    relative_size = rel_size(predator, prey)
    chase = chase_skill(prey) - chase_skill(predator)

    size = clamp(relative_size / 3 * 100, 0, 100)
    defense = clamp(prey.get("defense") * relative_size, 0, 100)
    speed = clamp(50 + chase * 5, 0, 100) 


    rf = {'size': size, 'defense': defense, 'speed': speed, 'toughness': prey.get("toughness")}
    return rf

def rel_size(predator, prey):
    return prey.get("weight") / predator.get("weight")

def suitability(predator, prey, weights):
    payoff = clamp(rel_size(predator, prey) / 0.2 * 100, 0, 100) #20% is already enough meat, 0.2 compensates for this making 20% of the predator's meat enough.
    if prey.get("diet") == "meat": #Other carnivores have a greater risk to hunt, so the payoff is less.
        payoff = payoff / 2

    rf = risk_factors(predator, prey)

    total_risk = rf.get('size') * weights.get('size') + rf.get('defense') * weights.get('defense') + rf.get('speed') * weights.get('speed') + rf.get('toughness') * weights.get('toughness')
    risk = total_risk / sum(weights.values()) #Divide it by total amount of weights there is.



    return clamp((payoff - risk + 100) / 2, 1, 100)

def worth_showing(predator, prey):
    if(predator.get('name') == prey.get('name')):
        return False
    elif (rel_size(predator, prey) < 0.05):
        return False
    elif(rel_size(predator, prey) > 6):
        return False
    else:
        return True


for animal in animaldata:
    print(animal.get("name"))


Chosen_predator = None

while True:

    print("Which predator are you?")
    Wanted_predator = input().strip().lower()

    for animal in animaldata:
        if Wanted_predator == animal.get('name'):
            Chosen_predator = animal.copy()

    if Chosen_predator != None:
        break

    print("You can only pick a predator out of the above given list.")


        


animal_scores = {}
for prey in animaldata:
    name = prey.get("name")

    if worth_showing(Chosen_predator, prey) == True:
        score = suitability(Chosen_predator, prey, weights)
        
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

