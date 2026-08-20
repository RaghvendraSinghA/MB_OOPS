import random

from battle_arena.archer import Archer
from battle_arena.mage import Mage
from battle_arena.warrior import Warrior


def battle_arena_test():
    #Creating characters

    thor = Warrior("Thor", 120, 25, 10)

    merlin = Mage("Merlin", 80, 35, 5)

    robin = Archer("Robin", 100, 20, 8)



    # Thor attacks Merlin

    thor.attack(merlin)

    if merlin.is_alive():
        print("Merlin is alive")
    else:
        print("Merlin is dead")


    # Merlin attacks Thor
    merlin.attack(thor)

    print(merlin)
    print(thor)

    if thor.is_alive():
        print("Thor is alive")
    else:
        print("Thor is dead")


    # Robin attacks Merlin
    robin.attack(merlin)

    print(robin)
    print(merlin)

    if merlin.is_alive():
        print("Merlin is alive")
    else:
        print("Merlin is dead")


    # Battle till death

    player = 1

    while True:

        if(player == 1 ):
            merlin.attack(thor)
        else:
            thor.attack(merlin)


        if(merlin.is_alive() == False):
            print("Thor! Chotimaster wins")
            break

        if(thor.is_alive() == False):
            print("Merlin wins")
            break

        player = random.choices([0, 1], weights=[60, 40])[0]
                    # Only merlin was winning 99% of time without this logic.


def main():
    battle_arena_test()







if __name__ =="__main__":
    main()