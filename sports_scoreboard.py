class Sport:
    def __init__(self, player, score):
        self.__player = player
        self.__score = score

    def info(self):
        return f'Player: {self.__player}, Score: {self.__score}'

    def play(self):
        return 'Game is on'

    def get_score(self):
        return self.__score

    def set_score(self, score):
        if isinstance(score, int) and score >= 0:
            self.__score = score
        else:
            print('Invalid score. Please enter a non-negative integer.')


class Cricket(Sport):
    def __init__(self, player, score):
        super().__init__(player, score)

    def play(self):
        return 'Cricket game is on'


class Football(Sport):
    def __init__(self, player, score):
        super().__init__(player, score)

    def play(self):
        return 'Football game is on'


# create instances of sports
cricket = Cricket('John', 100)
football = Football('Mike', 50)

# display all sports at once
sports = [cricket, football]
for sport in sports:
    print(sport.info())
    print(sport.play())

# try a direct attribute change to see why it fails
try:
    cricket.__score = 200
except AttributeError:
    print('Cannot access private attribute directly.')

# use the setter to update scores safely
cricket.set_score(200)
print(cricket.get_score())
