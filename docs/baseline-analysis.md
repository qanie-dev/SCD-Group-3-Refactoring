
## 3. Identified Code Smells

### Smell 1: Long Method
The original get_score() function handled three different scoring situations: equal scores, endgame scores, and normal play. This made the function difficult to understand and maintain.

**Technique:** Extract Method.

### Smell 2: Complex Conditional Logic
The original scoring logic contained multiple conditional statements to determine advantage and winning situations. This made the endgame conditions harder to read.

**Technique:** Simplify Conditional Expression.

### Smell 3: Magic Numbers
Values such as 0, 1, 2, 3, and 4 represented tennis scoring rules without meaningful names.

**Technique:** Replace Magic Number with Symbolic Constant.

### Smell 4: Temporary Variable
The original implementation used a temporary result variable that was repeatedly assigned in different branches before being returned.

**Technique:** Remove the unnecessary temporary variable by returning results directly.

### Smell 5: Unnamed Collection
The original implementation created a list of tennis score names inside the normal-play scoring function. Its purpose was not represented by a meaningful name.

**Technique:** Introduce a Named Constant.

### Smell 6. Characterization Testing Strategy

Before refactoring, the original tennis scoring behavior was examined for equal scores, normal in-play scores, advantage situations, and winning situations.

Characterization tests were used to capture the expected output of the scoring function. After each refactoring, the test suite was executed to verify that the external behavior remained unchanged.

The final test suite contains 19 tests covering the main tennis scoring scenarios.