import csv
import json
import random


def main():
    outputDict = {"1":[],}
    ownedCharacters = []

    with open("owned_characters.csv", "r") as characterIDs:
        IDs = csv.reader(characterIDs)
        for ID in IDs:
            for i in range(len(ID) - 1):
                ownedCharacters.append(int(ID[i]))

    with open("currentlesson.json",) as file:
        scheduleInfo = json.load(file)
        keys = scheduleInfo.keys()
        for key in keys:
            lessonAreaList = scheduleInfo.get(key)
            for i in range(len(lessonAreaList)):
                lessonAreaList[i].update({"UniqueId":getRandomCharacterId(ownedCharacters)})
                outputDict.update({key:lessonAreaList})


    with open("output.json", "w") as file:
       json.dump(outputDict, file)

def getRandomCharacterId(ownedCharacters: list):
    print(ownedCharacters)
    characterID = ownedCharacters[random.randint(0, len(ownedCharacters) - 1)]
    return characterID

if __name__ == "__main__":
    main()

