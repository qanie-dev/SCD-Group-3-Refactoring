
LOVE = 0
FIFTEEN = 1
THIRTY = 2
FORTY = 3
ENDGAME_THRESHOLD = 4

POINT_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]


class TennisScorer:

    def get_score(self, p1_score, p2_score, p1_name, p2_name):
        if p1_score == p2_score:
            return self.equal_score(p1_score)

        elif p1_score >= ENDGAME_THRESHOLD or p2_score >= ENDGAME_THRESHOLD:
            return self.endgame_score(p1_score, p2_score, p1_name, p2_name)

        else:
            return self.in_play_score(p1_score, p2_score)

    def equal_score(self, score):
        if score == LOVE:
            return "Love-All"
        elif score == FIFTEEN:
            return "Fifteen-All"
        elif score == THIRTY:
            return "Thirty-All"
        else:
            return "Deuce"

    def endgame_score(self, p1_score, p2_score, p1_name, p2_name):
        diff = p1_score - p2_score

        if abs(diff) == 1:
            winner = p1_name if diff > 0 else p2_name
            return "Advantage " + winner

        winner = p1_name if diff > 0 else p2_name
        return "Win for " + winner

    def in_play_score(self, p1_score, p2_score):
        return POINT_NAMES[p1_score] + "-" + POINT_NAMES[p2_score]


def get_score(p1_score, p2_score, p1_name, p2_name):
    scorer = TennisScorer()
    return scorer.get_score(p1_score, p2_score, p1_name, p2_name)
