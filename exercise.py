import math
import numpy as np
import pandas as pd

# Here we are importing the match data using pandas, and filtering based on which team it is and which season it is (the latest one)
# To do the women's team, change 'RU-M' to 'RU-W'
all_matches = pd.read_csv('matches.csv')
team = 'RU-M'
season_matches = all_matches[(all_matches['team_id'] == team) & (all_matches['season_id'] == '2025-26')]

#Here we are taking columns (or features!) from the data, and saving them as arrays
goals = season_matches['team_goals'].to_numpy()
shots = season_matches['team_shots'].to_numpy()
home_away = season_matches['home_away'].to_numpy()   # 'Home' or 'Away'
result = season_matches['result'].to_numpy()         # 'W', 'D' or 'L'
print(team, len(goals))

# 1. What is our average goals per game? What is the median?
#Use aggregate functions!


# 2. Do we win more at home or away?
#result[home_away == 'Home'] keeps only the home results. Then np.mean(... == 'W') gives the fraction that are wins. Do the same for 'Away'.




# 3. Do more shots mean more goals?
#find the correlation coefficient (np.corrcoef(shots, goals)) - this outputs a matrix, and the number that isn't one is out r value.  




# 4. If we guessed the same score as last game, how wrong would we be on average?
#goals[:-1] is every game but the last (your guesses), and goals[1:] is every game but the first (what actually happened). Subtract them, then use np.abs and np.mean.



# 5. What is the chance of scoring exactly 3 goals next game?
# Hint: use the Poisson formula from the slide: avg ** k * np.exp(-avg) / math.factorial(k)
