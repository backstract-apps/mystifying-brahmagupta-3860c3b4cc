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




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class UserSettings(Base):
    __tablename__ = 'user_settings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    theme_preference = Column(String, primary_key=False )
    timezone = Column(String, primary_key=False )
    notification_settings = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Sessions(Base):
    __tablename__ = 'sessions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    token = Column(String, primary_key=False )
    expires_at = Column(DateTime, primary_key=False )
    device_info = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Projects(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True, autoincrement=True )
    owner_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    color_code = Column(String, primary_key=False )
    is_archived = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Tasks(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    assignee_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    due_date = Column(DateTime, primary_key=False )
    priority_level = Column(Integer, primary_key=False )
    is_completed = Column(Integer, primary_key=False )
    recurrence_rule = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Subtasks(Base):
    __tablename__ = 'subtasks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    task_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    order_index = Column(Integer, primary_key=False )
    is_completed = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Tags(Base):
    __tablename__ = 'tags'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    color = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class TaskTags(Base):
    __tablename__ = 'task_tags'
    task_id = Column(Integer, primary_key=True )
    tag_id = Column(Integer, primary_key=True )


class Reminders(Base):
    __tablename__ = 'reminders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    task_id = Column(Integer, primary_key=False )
    remind_at = Column(DateTime, primary_key=False )
    reminder_type = Column(String, primary_key=False )
    location_details = Column(String, primary_key=False )
    is_triggered = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


