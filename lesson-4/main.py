from dataclasses import dataclass

@dataclass
class Counter:
    state: int


def inc(counter: Counter):
    counter.state += 1
    return

def dec(counter: Counter):
    counter.state -= 1
    return

def main():
    count = Counter(0)

    actions = ["inc", "dec", "quit"]
    action = ""

    while True:
        print("Counter: " + str(count.state))
        action = input("[inc], [dec], [quit]> ")

        if action not in actions:
            print("Invalid action.")
        elif action == actions[0]:
            inc(count)
        elif action == actions[1]:
            dec(count)
        else:
            break


if __name__ == "__main__":
    main()
