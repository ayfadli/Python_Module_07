from __future__ import annotations
from abc import ABC, abstractmethod

# Assuming your ex0 exposes Creature, or import it directly from its file
from ex0.creatures import Creature


class HealCapability(ABC):
    @abstractmethod
    def heal(self, target: Creature | None = None) -> str:
        """Apply a healing action."""


class TransformCapability(ABC):
    is_transformed: bool

    @abstractmethod
    def transform(self) -> str:
        """Switch to transformed form."""

    @abstractmethod
    def revert(self) -> str:
        """Return to normal form."""
