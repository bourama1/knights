from logic import *

AKnight = Symbol("A is a Knight")
AKnave = Symbol("A is a Knave")

BKnight = Symbol("B is a Knight")
BKnave = Symbol("B is a Knave")

CKnight = Symbol("C is a Knight")
CKnave = Symbol("C is a Knave")

# Puzzle 0
# A says "I am both a knight and a knave."
statement = And(AKnight, AKnave)
knowledge0 = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),
    Implication(AKnight, statement),
    Implication(AKnave, Not(statement))
)

# Puzzle 1
# A says "We are both knaves."
statement = And(AKnave, BKnave)
# B says nothing.
knowledge1 = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),
    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave)),
    Implication(AKnight, statement),
    Implication(AKnave, Not(statement))
)

# Puzzle 2
# A says "We are the same kind."
statementA = Or(And(AKnight, BKnight), And(AKnave, BKnave))
# B says "We are of different kinds."
statementB = Or(And(AKnight, BKnave), And(AKnave, BKnight))
knowledge2 = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),
    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave)),
    Implication(AKnight, statementA),
    Implication(AKnave, Not(statementA)),
    Implication(BKnight, statementB),
    Implication(BKnave, Not(statementB))
)

# Puzzle 3
# A says either "I am a knight." or "I am a knave.", but you don't know which.
statementA = Or(AKnight, AKnave)
# B says "A said 'I am a knave'."
statementB0 = AKnave
# B says "C is a knave."
statementB1 = CKnave
# C says "A is a knight."
statementC = AKnight
knowledge3 = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),
    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave)),
    Or(CKnight, CKnave),
    Not(And(CKnight, CKnave)),
    Implication(AKnight, statementA),
    Implication(AKnave, Not(statementA)),
    Implication(BKnight, statementB0),
    Implication(BKnave, Not(statementB0)),
    Implication(BKnight, statementB1),
    Implication(BKnave, Not(statementB1)),
    Implication(CKnight, statementC),
    Implication(CKnave, Not(statementC))
)


def main():
    symbols = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]
    puzzles = [
        ("Puzzle 0", knowledge0),
        ("Puzzle 1", knowledge1),
        ("Puzzle 2", knowledge2),
        ("Puzzle 3", knowledge3)
    ]
    for puzzle, knowledge in puzzles:
        print(puzzle)
        if len(knowledge.conjuncts) == 0:
            print("    Not yet implemented.")
        else:
            for symbol in symbols:
                if model_check(knowledge, symbol):
                    print(f"    {symbol}")


if __name__ == "__main__":
    main()
