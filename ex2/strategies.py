from __future__ import annotations
from abc import ABC, abstractmethod

# Import the base Creature and the Capabilities so we can check them
from ex0.creatures import Creature
from ex1.capabilities import HealCapability, TransformCapability


class InvalidStrategyError(Exception):
    """Exception raised when a strategy is used on an incompatible creature."""
    pass


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """Check if the creature is suitable for this strategy."""
        pass

    @abstractmethod
    def act(self, creature: Creature) -> None:
        """Execute the strategy's battle sequence."""
        pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        # Suitable for ANY creature
        return True

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' for this normal strategy"
            )
        print(creature.attack())


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        # Suitable ONLY for creatures with HealCapability
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' for this defensive"
                f" strategy"
            )
        print(creature.attack())
        # We must tell Python that we are sure
        # this creature has the heal method
        if isinstance(creature, HealCapability):
            print(creature.heal())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        # Suitable ONLY for creatures with TransformCapability
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' for this"
                f" aggressive strategy"
            )

        # We must tell Python that we are sure this creature has these methods
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())
