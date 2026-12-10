from pydantic import BaseModel, ConfigDict, Field


class GetPlayerResponseBody(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    level: int
    attribute_points: int
    current_xp: int
    xp_to_next_level: int
    coins: int
    daily_streak: int


class RegisterPlayerSchema(BaseModel):
    name: str = Field(min_length=1, max_length=20)


# * Attributes (GET & PATCH)
class AttributeAllocation(BaseModel):
    attribute_id: int
    points_to_add: int = Field(gt=0)


class PatchAttributesSchema(BaseModel):
    allocations: list[AttributeAllocation]


class PlayerAttributeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    attribute_id: int
    current_value: float


class PlayerAttributesResponse(BaseModel):
    attribute_points: int
    attributes: list[PlayerAttributeResponse]