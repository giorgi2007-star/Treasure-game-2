import random
import math

# otaxebis nivotebi
forest = ["map", "coin"]
cave = ["sword", "potion"]
river = ["coin", "potion"]
tower = ["key"]

inventory = []
current_room = "forest"
qulebi = 0
energia = 100
nabijebi = 0

print("Tamashi daiwyo! Shen xar forest-shi.")

while energia > 0:
    print("-------------------------")
    print("Shen xar aq:", current_room)
    archeva = input("ra ginda qna? (move, take, inventory, status, quit): ")

    if archeva == "quit":
        print("naxvamdis!")
        break

    elif archeva == "status":
        print("qulebi:", qulebi)
        print("energia:", energia)
        print("invetarshi gaqvs:", len(inventory), "nivti")

    elif archeva == "inventory":
        for x in inventory:
            print("-", x)
        if len(inventory) == 0:
            print("parielia...")

    elif archeva == "take":
        nivti = ""
        # vityvebit romel otaxshi ra aris
        if current_room == "forest" and len(forest) > 0:
            nivti = forest.pop()  # bolo nivts igebs
        elif current_room == "cave" and len(cave) > 0:
            nivti = cave.pop()
        elif current_room == "river" and len(river) > 0:
            nivti = river.pop()
        elif current_room == "tower" and len(tower) > 0:
            nivti = tower.pop()
        else:
            print("aq araferia!")

        if nivti != "":
            inventory.append(nivti)
            # qulebis datvla
            if nivti == "key":
                qulebi = qulebi + 10
            elif nivti == "map":
                qulebi = qulebi + 8
            elif nivti == "sword":
                qulebi = qulebi + 7
            elif nivti == "coin":
                qulebi = qulebi + 5
            elif nivti == "potion":
                qulebi = qulebi + 6
            print("aiige:", nivti)

    elif archeva == "move":
        sad = input("sad midixart? (forest, cave, river, tower, treasure_room): ")

        # winapirobebi treasure_room-istvis
        if sad == "treasure_room":
            aqvs_key = False
            aqvs_map = False
            for n in inventory:
                if n == "key": aqvs_key = True
                if n == "map": aqvs_map = True

            if aqvs_key and aqvs_map and qulebi >= 20 and len(inventory) >= 3:
                print("MOGEBA! Shen ipove ganzi!")
                break
            else:
                print("ver shedi xar! ra ginda aq?")

        elif sad == "forest" or sad == "cave" or sad == "river" or sad == "tower":
            current_room = sad
            dakleba = random.randint(5, 15)
            energia = energia - dakleba
            nabijebi = nabijebi + 1
            print("gadaxvedi!", dakleba, "energia dakvlda")

            # math-is gamoyeneba bonusistvis
            if nabijebi % 3 == 0:
                bonus = math.ceil(qulebi / 10)
                energia = energia + bonus
                print("bonusi mogeca:", bonus)
        else:
            print("araswori saxeli!")

if energia <= 0:
    print("waage! energia damtavrda.")