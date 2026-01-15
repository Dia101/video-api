from enum import Enum
from sqlalchemy import String, Integer, DateTime, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Interval
from datetime import datetime
from datetime import timedelta

from app.config import Base


class VideoStatus(str, Enum):
    new = "new"
    transcoded = "transcoded"
    recognized = "recognized"


class Video(Base):
    __tablename__ = "videos"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    video_path: Mapped[str] = mapped_column(String, nullable=False)
    start_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    duration: Mapped[timedelta] = mapped_column(Interval, nullable=False)
    camera_number: Mapped[int] = mapped_column(Integer, nullable=False)
    location: Mapped[str] = mapped_column(String, nullable=False)

    status: Mapped[VideoStatus] = mapped_column(
        SAEnum(VideoStatus, name="video_status"),
        nullable=False,
        default=VideoStatus.new,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
    )
