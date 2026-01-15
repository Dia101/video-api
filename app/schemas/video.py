from datetime import datetime, timedelta
from pydantic import BaseModel, Field

from app.models.video import VideoStatus


class VideoCreate(BaseModel):
    video_path: str = Field(min_length=1)
    start_time: datetime
    duration: timedelta
    camera_number: int = Field(gt=0)
    location: str = Field(min_length=1)


class VideoStatusUpdate(BaseModel):
    status: VideoStatus


class VideoRead(BaseModel):
    id: int
    video_path: str
    start_time: datetime
    duration: timedelta
    camera_number: int
    location: str
    status: VideoStatus
    created_at: datetime

    model_config = {"from_attributes": True}
