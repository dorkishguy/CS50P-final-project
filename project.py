import json
import random
import sys

def main():
    playerr = player()
    if len(sys.argv) > 1:
        if sys.argv[1] == "-r" or sys.argv[1] == "--reset":
            player_reset()
            sys.exit(1)
        if sys.argv[1] == "-s" or sys.argv[1] == "--stats":
            print(player_stats())
        elif sys.argv[1] == "-c" or sys.argv[1] == "--complete":
            if playerr["questrn"] != "":
                if sys.argv[2] == "y" or sys.argv[2] == "yes":
                    player_update_y()
                elif sys.argv[2] == "n" or sys.argv[2] == "no":
                    player_update_n()
            else:
                print("No quest going on")

    if playerr["name"] == "":
        name = input("Whats your name? ")
        player_edit("name", name) 

    if len(sys.argv) == 1:
        if playerr["questrn"] == {}:
            quest = gen_quest()
            player_edit("questrn", quest)
            print(f"Your quest is {quest['title']}, {quest['description']}")
        else:
            print(f"{playerr['questrn']['title']}, {playerr['questrn']['description']} is in progress")

def get_quests():
    with open("quests.json", "r") as file:
        return json.load(file)

quests = get_quests()["quests"]

def player():
    with open("player.json", "r") as file:
        return json.load(file)

def player_edit(key, value):
    with open("player.json", "r") as file:
        player = json.load(file)
        player[key] = value
    with open("player.json", "w") as file:
        json.dump(player, file)

def player_update_y():
    playerr = player()
    questrn = playerr["questrn"]
    player_edit("xp", questrn["xp"] + playerr["xp"])
    player_edit("streak", playerr["streak"] + 1)
    player_edit("quests_completed", playerr["quests_completed"] + 1)
    player_edit("total_quests", playerr["total_quests"] + 1)
    player_edit("questrn", {})

def player_update_n():
    playerr = player()
    player_edit("streak", 0)
    player_edit("total_quests", playerr["total_quests"] + 1)
    player_edit("questrn", {})

def player_stats():
        return f"""Your xp is {player()['xp']}
Your streak is {player()['streak']}
You have completed {player()['quests_completed']} quests
You have claimed {player()['total_quests']} quests"""

def player_reset():
    with open("player.json", "w") as file:
        file.write('{"name": "", "xp": 0, "streak": 0, "quests_completed": 0, "total_quests": 0, "questrn": {}}')

def gen_quest():
    return random.choice(quests)

if __name__ == "__main__":
    main()