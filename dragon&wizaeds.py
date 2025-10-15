# Simple card game: Dragon vs Wizard

Dpoint = 0
Wpoint = 0
draw = 0

while draw < 5:
    card = input("Enter the card type (diamond/club/heart/spade): ").lower()
    num = input("Is it a Number card? (Y/N): ").upper()
    draw += 1

    if card == "diamond" or card == "club":
        Dpoint += 1
    elif card == "heart" and num == 'Y':
        Wpoint += 1
    elif card == "heart" and num == 'N':
        Dpoint += 1
    else:  # spade or other cases
        Wpoint += 1

print("5 draws completed.")

if Dpoint > Wpoint:
    print("Dragon is the winner!")
else:
    print("Wizard is the winner!") 