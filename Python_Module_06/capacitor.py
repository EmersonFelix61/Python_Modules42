from ex3 import TransformCreatureFactory
from ex3.creatures import Creature, TransformCapability


def test_transform(creature: Creature) -> None:
    if not isinstance(creature, TransformCapability):
        raise TypeError("Creature cannot transform")

    print(creature.describe())
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(creature.revert())


def main() -> None:
    print("Testing Creature with transform capability")

    factory = TransformCreatureFactory()

    print(" base:")
    test_transform(factory.create_base())

    print(" evolved:")
    test_transform(factory.create_evolved())


if __name__ == "__main__":
    main()
