
# Before Refactoring - Design Model

The original tennis scoring implementation used a single get_score() function to handle all scoring situations. The scoring logic was not separated into a dedicated class.

## Original UML Class Diagram

```mermaid
classDiagram
    class TennisScorerModule {
        +get_score(p1_score, p2_score, p1_name, p2_name) str
        -result
        -scores
    }

    note for TennisScorerModule "One function handles equal scores, normal play, and endgame scoring"
```

## Design Description

- The original implementation used one main scoring function.
- Equal scores, normal scores, and endgame scores were handled inside the same function.
- A temporary result variable stored the output.
- A local list stored tennis point names.
- There was no dedicated TennisScorer class.
