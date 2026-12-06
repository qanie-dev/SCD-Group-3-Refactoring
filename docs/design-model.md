
# Improved Object-Oriented Design Model

The refactored tennis scoring system uses a TennisScorer class to organize related scoring responsibilities.

## UML Class Diagram

```mermaid
classDiagram
    class TennisScorer {
        +get_score(p1_score, p2_score, p1_name, p2_name) str
        +equal_score(score) str
        +endgame_score(p1_score, p2_score, p1_name, p2_name) str
        +in_play_score(p1_score, p2_score) str
    }

    class ScoringConstants {
        +LOVE
        +FIFTEEN
        +THIRTY
        +FORTY
        +ENDGAME_THRESHOLD
        +POINT_NAMES
    }

    class PublicInterface {
        +get_score(p1_score, p2_score, p1_name, p2_name) str
    }

    PublicInterface ..> TennisScorer : creates and delegates to
    TennisScorer ..> ScoringConstants : uses
