# floor division & modulo in action 

total_team = 30

players_per_team = 11

full_team = total_team // players_per_team 

leftover = total_team  % players_per_team

print (f" Complete team: {full_team} ")

print (f" leftover team: {leftover} ")


player_id = 10

if player_id % 2 == 0:

    print (f" player ID: {player_id} is even ")
 
else:
    print (f" player ID: {player_id} is odd ")
