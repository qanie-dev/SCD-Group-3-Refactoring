
LOVE = 0
FIFTEEN = 1
THIRTY = 2
FORTY = 3
ENDGAME_THRESHOLD = 4


def get_score(p1_score, p2_score, p1_name, p2_name):
    if p1_score == p2_score:
        return equal_score(p1_score)

    elif p1_score >= ENDGAME_THRESHOLD or p2_score >= ENDGAME_THRESHOLD:
        return endgame_score(p1_score, p2_score, p1_name, p2_name)

    else:
        return in_play_score(p1_score, p2_score)


def equal_score(score):
    if score == LOVE:
        return "Love-All"
    elif score == FIFTEEN:
        return "Fifteen-All"
    elif score == THIRTY:
        return "Thirty-All"
    else:
        return "Deuce"


def endgame_score(p1_score, p2_score, p1_name, p2_name):
    diff = p1_score - p2_score

    if diff == 1:
        return "Advantage " + p1_name
    elif diff == -1:
        return "Advantage " + p2_name
    elif diff >= 2:
        return "Win for " + p1_name
    else:
        return "Win for " + p2_name


def in_play_score(p1_score, p2_score):
    scores = ["Love", "Fifteen", "Thirty", "Forty"]
    return scores[p1_score] + "-" + scores[p2_score]
