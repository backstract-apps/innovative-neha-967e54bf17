from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Roles(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role_id = Column(Integer, primary_key=False )
    client_id = Column(Integer, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    is_internal_staff = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Clients(Base):
    __tablename__ = 'clients'
    id = Column(Integer, primary_key=True, autoincrement=True )
    contact_user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    industry = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Projects(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True, autoincrement=True )
    client_id = Column(Integer, primary_key=False )
    project_manager_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    trade_show_name = Column(String, primary_key=False )
    budget = Column(Float, primary_key=False )
    due_date = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Tasks(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    assigned_to_id = Column(Integer, primary_key=False )
    creator_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    priority = Column(String, primary_key=False )
    due_date = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    is_client_visible = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Files(Base):
    __tablename__ = 'files'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    task_id = Column(Integer, primary_key=False )
    uploader_id = Column(Integer, primary_key=False )
    file_name = Column(String, primary_key=False )
    file_path = Column(String, primary_key=False )
    file_type = Column(String, primary_key=False )
    version = Column(Integer, primary_key=False )
    is_approved = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Comments(Base):
    __tablename__ = 'comments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    project_id = Column(Integer, primary_key=False )
    task_id = Column(Integer, primary_key=False )
    file_id = Column(Integer, primary_key=False )
    content = Column(String, primary_key=False )
    is_internal = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ApprovalWorkflows(Base):
    __tablename__ = 'approval_workflows'
    id = Column(Integer, primary_key=True, autoincrement=True )
    file_id = Column(Integer, primary_key=False )
    approver_id = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    notes = Column(String, primary_key=False )
    approval_date = Column(DateTime, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


