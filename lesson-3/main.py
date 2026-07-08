from dataclasses import dataclass

@dataclass
class Glass:
    capacity: int
    current_amount: int

    def pour_in(glass: Glass, amount: int):
        glass.current_amount += amount
        if glass.current_amount > glass.capacity:
            glass.current_amount = glass.capacity
        return

    def pour_out(glass: Glass, amount: int):
        glass.current_amount -= amount
        if glass.current_amount < 0:
            glass.current_amount = 0
        return

def main():
    glass = Glass(int(input("Capacity? ")), 0)

    actions = ["in", "out", "quit"]
    action = ""

    change = 0

    while True:
        print("Glass capacity: " + str(glass.capacity))
        print("Glass amount: " + str(glass.current_amount))

        action = input("Pour [in], pour [out], or [quit]? ")
        while action not in actions:
            print("Please input a valid action.")
            action = input("Pour [in], pour [out], or [quit]? ")
        
        if action == actions[0]: #in
            change = int(input("Amount? "))
            glass.pour_in(change)
        elif action == actions[1]: #out
            change = int(input("Amount? "))
            glass.pour_out(change)
        else:
            break

if __name__ == "__main__":
    main()
