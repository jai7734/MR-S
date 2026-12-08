from enum import StrEnum
from typing import Self
from pydantic import BaseModel, Field, model_validator


class CropHealthStatus(StrEnum):
    HEALTHY = "healthy"
    DISEASED = "diseased"
    UNKNOWN = "unknown"


class SeverityLevel(StrEnum):
    NONE = "none"
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"


class BoundingBox(BaseModel):
    x_min: float = Field(ge=0.0, le=1.0, description="Normalized left coordinate")
    y_min: float = Field(ge=0.0, le=1.0, description="Normalized top coordinate")
    x_max: float = Field(ge=0.0, le=1.0, description="Normalized right coordinate")
    y_max: float = Field(ge=0.0, le=1.0, description="Normalized bottom coordinate")

    @model_validator(mode="after")
    def validate_box_coordinates(self) -> Self:
        if self.x_min >= self.x_max or self.y_min >= self.y_max:
            raise ValueError("Bounding box min coordinates must be strictly less than max coordinates.")
        return self


class ConditionDetection(BaseModel):
    condition_name: str = Field(min_length=1)
    confidence: float = Field(ge=0.0, le=1.0)
    severity: SeverityLevel = SeverityLevel.NONE
    bbox: BoundingBox | None = None


class CropAnalysisResult(BaseModel):
    image_id: str = Field(min_length=1)
    crop_type: str = Field(min_length=1)
    status: CropHealthStatus
    detections: list[ConditionDetection] = Field(default_factory=list)
    recommended_actions: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_status_and_detections(self) -> Self:
        if self.status == CropHealthStatus.DISEASED and not self.detections:
            raise ValueError("A 'diseased' status requires at least one detection entry.")
        if self.status == CropHealthStatus.HEALTHY and self.detections:
            raise ValueError("A 'healthy' status cannot contain disease detections.")
        return self
