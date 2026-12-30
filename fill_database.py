import sqlite3
import csv
import random

conn =  sqlite3.connect(":memory:")

c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS animals
            (id INTEGER, 
            species TEXT, 
            human_name TEXT, 
            weight INTEGER, 
            speed INTEGER, 
            stamina INTEGER,
            defense INTEGER, 
            toughness INTEGER, 
            diet TEXT, 
            build text)''')

c.execute('''CREATE TABLE IF NOT EXISTS photos 
            (id INTEGER PRIMARY KEY, 
            animal_id INTEGER, 
            file TEXT, 
            credit TEXT, 
            license TEXT)''') 

c.execute('''CREATE TABLE IF NOT EXISTS habitats 
            (animal_id INTEGER, 
            environment TEXT)''')

c.execute('''CREATE TABLE IF NOT EXISTS swipes 
            (id INTEGER, 
            player TEXT, 
            predator_id INTEGER, 
            animal_id INTEGER, 
            answer TEXT, 
            time INTEGER)''')

with open("names.txt", encoding="utf-8") as file:
    names = file.read().splitlines()

random.shuffle(names) #prevent the same name being picked twice

builds = {}

with open("builds.csv", encoding= "utf-8") as file:
    for row in csv.DictReader(file):
        builds[row["build"]] = row


with open("animals.csv", encoding= "utf-8") as file:
    for animal in csv.DictReader(file):

        weight = float(animal["weight"])
        defense = float(animal['defense'])
        toughness = float(animal['toughness'])
        enviroment = animal['environment']
        build = animal['build']
        diet = animal['diet']

        builds_row = builds[animal["build"]]
        speed = builds_row["speed"]
        stamina = builds_row["stamina"]


        human_name = names.pop() #random name

        
        c.execute("""INSERT INTO animals VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", 
                (float(animal['id']), 
                animal['species'], 
                human_name, 
                weight, 
                speed, 
                stamina, 
                defense, 
                toughness, 
                diet, 
                build ))

        c.execute("""INSERT INTO photos(animal_id, file, credit, license) VALUES(?, ?, ?, ?)""",(
                  float(animal['id']),
                  animal['file'],
                  animal['credit'],
                  animal['license']))

        if enviroment == "both":
            c.execute("INSERT INTO habitats VALUES(?, ?)", (float(animal['id']), "savannah"))
            c.execute("INSERT INTO habitats VALUES(?, ?)", (float(animal['id']), "jungle"))
        else:
            c.execute("INSERT INTO habitats VALUES(?, ?)", (float(animal['id']), enviroment))



        


    



conn.commit()