
file = open("scores.txt")
records=[]
for line in file:
    records.append(line.strip())

file.close()

print("All players scores: ")
for r in records:
    print(r)

game_choice = input("Enter the game you want to view: ")
player = []
for r in records:
    name, game, score = r.split(", ")
    if game.lower() == game_choice.lower():
        player.append((name, int(score)))
        

if player:
    print("Player who play ", game_choice + ":")
    for name, score in player:
        print(name ,"-", score)

    top_name = player[0][0]
    top_score = player[0][1]
    for name, score in player:
        top_score = score
        top_name = name
    print("Highest score for" , game_choice + ":", top_score, top_name)
else:
    print("No players found")
    
                       
print("Thanks for checking the leaderboard!")
