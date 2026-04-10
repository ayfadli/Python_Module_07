import itertools

from ex0.creatures import FlameFactory, AquaFactory
from ex1.creatures import HealingCreatureFactory, TransformCreatureFactory
from ex2.strategies import NormalStrategy, DefensiveStrategy, AggressiveStrategy, InvalidStrategyError


def battle(opponents: list[tuple]) -> None:
    """
    Runs a tournament where every opponent fights every other opponent once.
    opponents: A list of tuples, e.g., [(Factory, Strategy), (Factory, Strategy)]
    """
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    matches = list(itertools.combinations(opponents, 2))

    for match in matches:
        # Unpack the match into player 1 and player 2
        (factory1, strat1), (factory2, strat2) = match

        # Spawn fresh base creatures for the fight
        fighter1 = factory1.create_base()
        fighter2 = factory2.create_base()

        print("* Battle *")
        print(fighter1.describe())
        print("VS.")
        print(fighter2.describe())
        print("now fight!")

        try:
            # Execute the specific strategies for each creature
            strat1.act(fighter1)
            strat2.act(fighter2)
            
        except InvalidStrategyError as e:
            # If a strategy is incompatible, print the error and abort everything
            print(f"Battle error, aborting tournament: {e}")
            return  


if __name__ == "__main__":
    
    # Instantiate all our factories
    flame_fac = FlameFactory()
    aqua_fac = AquaFactory()
    heal_fac = HealingCreatureFactory()
    transform_fac = TransformCreatureFactory()

    # Instantiate all our strategies
    norm_strat = NormalStrategy()
    def_strat = DefensiveStrategy()
    agg_strat = AggressiveStrategy()

    print("Tournament 0 (basic)")
    print("[(Flameling+Normal), (Healing+Defensive)]")
    tournament_0 = [
        (flame_fac, norm_strat),
        (heal_fac, def_strat)
    ]
    battle(tournament_0)
    print()

    print("Tournament 1 (error)")
    print("[(Flameling+Aggressive), (Healing+Defensive)]")
    tournament_1 = [
        (flame_fac, agg_strat), # This will cause an error! Flameling can't transform.
        (heal_fac, def_strat)
    ]
    battle(tournament_1)
    print()

    print("Tournament 2 (multiple)")
    print("[(Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive)]")
    tournament_2 = [
        (aqua_fac, norm_strat),
        (heal_fac, def_strat),
        (transform_fac, agg_strat)
    ]
    battle(tournament_2)