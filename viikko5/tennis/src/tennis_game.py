POINTS_TO_WIN = 4
DEUCE_POINTS = 3
SCORE_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):
        if self.player1_score == self.player2_score:
            return self._get_tied_score()
        if self._is_endgame():
            return self._get_endgame_score()
        return self._get_early_game_score()

    def _is_endgame(self):
        return (self.player1_score >= POINTS_TO_WIN
                or self.player2_score >= POINTS_TO_WIN)

    def _get_tied_score(self):
        if self.player1_score >= DEUCE_POINTS:
            return "Deuce"
        return SCORE_NAMES[self.player1_score] + "-All"

    def _get_endgame_score(self):
        score_difference = self.player1_score - self.player2_score

        if score_difference == 1:
            return "Advantage player1"
        if score_difference == -1:
            return "Advantage player2"
        if score_difference >= 2:
            return "Win for player1"
        return "Win for player2"

    def _get_early_game_score(self):
        player1_text = SCORE_NAMES[self.player1_score]
        player2_text = SCORE_NAMES[self.player2_score]
        return player1_text + "-" + player2_text
