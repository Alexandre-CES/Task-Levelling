from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./dev.db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    DEFAULT_ATTRIBUTES: list[dict[str, str | float]] = [
        {
            "name": "Strength",
            "short_name": "STR",
            "icon": "dumbbell",
            "decay_rate_per_miss": 0.2,
        },
        {
            "name": "Intelligence",
            "short_name": "INT",
            "icon": "brain",
            "decay_rate_per_miss": 0.2,
        },
        {
            "name": "Dexterity",
            "short_name": "DEX",
            "icon": "zap",
            "decay_rate_per_miss": 0.2,
        },
        {
            "name": "Charisma",
            "short_name": "CHA",
            "icon": "sparkles",
            "decay_rate_per_miss": 0.2,
        },
        {
            "name": "Endurance",
            "short_name": "END",
            "icon": "shield",
            "decay_rate_per_miss": 0.2,
        },
    ]


settings = Settings()
