# M13P3 Module 13 Patrick Chang

#define variables
def show_players(players):
  print("Player\t\tAverage")
  print("-----------------------")
  for name in players:
    print(name + "\t\t" + format(players[name], ".3f"))


players = {}

infile = open("players.txt", "r")

#loop function
for line in infile:
  line = line.strip()
  if line != "":
    parts = line.split(",")
    name = parts[0]
    avg = float(parts[1])
    players[name] = avg

infile.close()

show_players(players)