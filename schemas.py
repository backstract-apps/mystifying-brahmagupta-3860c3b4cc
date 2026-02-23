from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    theme_preference: Optional[str]=None
    timezone: Optional[str]=None
    notification_settings: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUserSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    theme_preference: Optional[str]=None
    timezone: Optional[str]=None
    notification_settings: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Sessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    token: Optional[str]=None
    expires_at: Optional[Any]=None
    device_info: Optional[str]=None
    created_at: Optional[Any]=None


class ReadSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    token: Optional[str]=None
    expires_at: Optional[Any]=None
    device_info: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    color_code: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None


class ReadProjects(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    color_code: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    project_id: Optional[Union[int, float]]=None
    assignee_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    priority_level: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    recurrence_rule: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    project_id: Optional[Union[int, float]]=None
    assignee_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    priority_level: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    recurrence_rule: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Subtasks(BaseModel):
    task_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None


class ReadSubtasks(BaseModel):
    task_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskTags(BaseModel):
    task_id: int
    tag_id: int


class ReadTaskTags(BaseModel):
    task_id: int
    tag_id: int
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    task_id: Optional[Union[int, float]]=None
    remind_at: Optional[Any]=None
    reminder_type: Optional[str]=None
    location_details: Optional[str]=None
    is_triggered: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None


class ReadReminders(BaseModel):
    task_id: Optional[Union[int, float]]=None
    remind_at: Optional[Any]=None
    reminder_type: Optional[str]=None
    location_details: Optional[str]=None
    is_triggered: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostReminders(BaseModel):
    task_id: Optional[Union[int, float]]=None
    remind_at: Optional[str]=None
    reminder_type: Optional[str]=None
    location_details: Optional[str]=None
    is_triggered: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    color_code: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSessionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    token: Optional[str]=None
    expires_at: Optional[str]=None
    device_info: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubtasks(BaseModel):
    task_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    color_code: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    token: Optional[str]=None
    expires_at: Optional[str]=None
    device_info: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    project_id: Optional[Union[int, float]]=None
    assignee_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date: Optional[str]=None
    priority_level: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    recurrence_rule: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskTagsTaskId(BaseModel):
    task_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostUserSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    theme_preference: Optional[str]=None
    timezone: Optional[str]=None
    notification_settings: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubtasksId(BaseModel):
    id: Union[int, float] = Field(...)
    task_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Union[int, float] = Field(...)
    project_id: Optional[Union[int, float]]=None
    assignee_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date: Optional[str]=None
    priority_level: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    recurrence_rule: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: Union[int, float] = Field(...)
    task_id: Optional[Union[int, float]]=None
    remind_at: Optional[str]=None
    reminder_type: Optional[str]=None
    location_details: Optional[str]=None
    is_triggered: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    theme_preference: Optional[str]=None
    timezone: Optional[str]=None
    notification_settings: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskTags(BaseModel):
    task_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_tags_task_id"""
    task_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubtasksIdQueryParams(BaseModel):
    """Query parameter validation for get_subtasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubtasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_subtasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for get_task_tags_task_id"""
    task_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
