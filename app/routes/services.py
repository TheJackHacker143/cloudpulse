from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database.connection import get_db
from app.models.service import MonitoredService
from app.models.user import User
from app.schemas.service import ServiceCreate, ServiceUpdate, ServiceResponse
from app.auth.dependencies import get_current_user
from app.utils.logger import get_logger

router = APIRouter(prefix="/services", tags=["Monitored Services"])
logger = get_logger(__name__)


@router.post("/", response_model=ServiceResponse, status_code=status.HTTP_201_CREATED)
def create_service(
    service_data: ServiceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new service to monitor. Requires authentication."""
    new_service = MonitoredService(
        name=service_data.name,
        url=service_data.url,
        description=service_data.description,
        owner_id=current_user.id
    )
    db.add(new_service)
    db.commit()
    db.refresh(new_service)
    logger.info(f"Service created: {new_service.name} by user: {current_user.username}")
    return new_service


@router.get("/", response_model=List[ServiceResponse])
def list_services(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all services belonging to the current user."""
    services = db.query(MonitoredService).filter(
        MonitoredService.owner_id == current_user.id
    ).all()
    return services


@router.get("/{service_id}", response_model=ServiceResponse)
def get_service(
    service_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a single service by ID."""
    service = db.query(MonitoredService).filter(
        MonitoredService.id == service_id,
        MonitoredService.owner_id == current_user.id
    ).first()

    if not service:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Service not found"
        )
    return service


@router.put("/{service_id}", response_model=ServiceResponse)
def update_service(
    service_id: int,
    service_data: ServiceUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a monitored service. Only the owner can update."""
    service = db.query(MonitoredService).filter(
        MonitoredService.id == service_id,
        MonitoredService.owner_id == current_user.id
    ).first()

    if not service:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Service not found"
        )

    # Only update fields that were actually sent in the request
    update_data = service_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(service, field, value)

    db.commit()
    db.refresh(service)
    logger.info(f"Service updated: {service.name} by user: {current_user.username}")
    return service


@router.delete("/{service_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_service(
    service_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a monitored service. Only the owner can delete."""
    service = db.query(MonitoredService).filter(
        MonitoredService.id == service_id,
        MonitoredService.owner_id == current_user.id
    ).first()

    if not service:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Service not found"
        )

    db.delete(service)
    db.commit()
    logger.info(f"Service deleted: id={service_id} by user: {current_user.username}")
