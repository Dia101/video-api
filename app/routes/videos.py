from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.config import get_session
from app.models import Video, VideoStatus
from app.schemas import VideoCreate, VideoRead, VideoStatusUpdate

router = APIRouter(prefix="/videos", tags=["videos"])


@router.post("", response_model=VideoRead, status_code=201)
def create_video(payload: VideoCreate, session: Session = Depends(get_session)):
    if payload.duration.total_seconds() <= 0:
        raise HTTPException(status_code=422, detail="duration must be positive")

    video = Video(
        video_path=payload.video_path,
        start_time=payload.start_time,
        duration=payload.duration,
        camera_number=payload.camera_number,
        location=payload.location,
        status=VideoStatus.new,
    )
    session.add(video)
    session.commit()
    session.refresh(video)
    return video


@router.get("", response_model=list[VideoRead])
def list_videos(
        session: Session = Depends(get_session),
        status: Annotated[list[VideoStatus] | None, Query()] = None,
        camera_number: Annotated[list[int] | None, Query()] = None,
        location: Annotated[list[str] | None, Query()] = None,
        start_time_from: datetime | None = None,
        start_time_to: datetime | None = None,
):
    query = select(Video)

    if status:
        query = query.where(Video.status.in_(status))
    if camera_number:
        query = query.where(Video.camera_number.in_(camera_number))
    if location:
        query = query.where(Video.location.in_(location))
    if start_time_from:
        query = query.where(Video.start_time >= start_time_from)
    if start_time_to:
        query = query.where(Video.start_time <= start_time_to)

    return session.execute(query).scalars().all()


@router.get("/{video_id}", response_model=VideoRead)
def get_video(video_id: int, session: Session = Depends(get_session)):
    video = session.get(Video, video_id)
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")
    return video


@router.patch("/{video_id}/status", response_model=VideoRead)
def update_status(
        video_id: int,
        payload: VideoStatusUpdate,
        session: Session = Depends(get_session),
):
    video = session.get(Video, video_id)
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    video.status = payload.status
    session.commit()
    session.refresh(video)
    return video
