from datetime import datetime
from enum import Enum

from pydantic import (
    BaseModel,
    Field,
    ValidationError,
    model_validator,
)


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1, le=10000)

    @model_validator(mode="after")
    def validate_mission(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with M")

        has_leader = False
        experienced = 0

        for member in self.crew:
            if member.rank in (Rank.CAPTAIN, Rank.COMMANDER):
                has_leader = True

            if member.years_experience >= 5:
                experienced += 1

            if not member.is_active:
                raise ValueError("All crew members must be active")

        if not has_leader:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )

        # Multiplication also handles odd-sized crews without rounding down.
        if self.duration_days > 365 and experienced * 2 < len(self.crew):
            raise ValueError(
                "Long missions require at least 50% experienced crew"
            )

        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=" * 40)

    crew = [
        CrewMember(
            member_id="CM001",
            name="Sarah Connor",
            rank=Rank.COMMANDER,
            age=40, specialization="Mission Command", years_experience=15),
        CrewMember(
            member_id="CM002",
            name="John Smith",
            rank=Rank.LIEUTENANT,
            age=32,
            specialization="Navigation",
            years_experience=8
        ),
        CrewMember(
            member_id="CM003",
            name="Alice Johnson",
            rank=Rank.OFFICER,
            age=25,
            specialization="Engineering",
            years_experience=3
        )
    ]

    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date=datetime.now(),
        duration_days=900,
        crew=crew,
        budget_millions=2500.0
    )

    print("Valid mission created:")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")

    for member in mission.crew:
        print(
            f"- {member.name} ({member.rank.value})"
            f" - {member.specialization}"
        )

    print("\n" + "=" * 40)

    try:
        SpaceMission(
            mission_id="M2024_MOON",
            mission_name="Moon Exploration",
            destination="Moon",
            launch_date=datetime.now(),
            duration_days=30,
            crew=crew[1:],
            budget_millions=500.0
        )
    except ValidationError as e:
        print("Expected validation error:")
        print(e)


if __name__ == "__main__":
    main()
