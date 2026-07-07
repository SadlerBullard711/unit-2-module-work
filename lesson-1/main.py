from dataclasses import dataclass


@dataclass
class Cat:
    name: str
    is_hungry: bool


def cat_sound(cat: Cat) -> str:
    if cat.is_hungry:
        return "hiss"
    else:
        return "meow"


def feed_cat(cat: Cat) -> None:
    cat.is_hungry = False

def main():
    kit = Cat("Kit", True)
    kat = Cat("Kat", True)

    actions = ["Kit", "Kat", "quit"]


    action = ""

    while True:
        print("Kit says " + cat_sound(kit))
        print("Kat says " + cat_sound(kat))

        print("Feed [Kit], Feed [Kat], [quit]?")
        action = input("> ")
        while action not in actions:
            print("Please provide a valid cat name or quit.")
            print("Feed [Kit], Feed [Kat], [quit]?")
            action = input("> ")
        
        if action == actions[0]: #Kit
            print("Feeding Kit")
            feed_cat(kit)
        elif action == actions[1]: #Kat
            print("Feeding Kat")
            feed_cat(kat)
        else:
            break
    pass

if __name__ == "__main__":
    main()