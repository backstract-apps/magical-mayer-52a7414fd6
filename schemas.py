from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    settings_json: Optional[str]=None
    is_admin: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    settings_json: Optional[str]=None
    is_admin: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    user_id: Optional[int]=None
    parent_project_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadProjects(BaseModel):
    user_id: Optional[int]=None
    parent_project_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    parent_task_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[datetime.date]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    recurrence_pattern: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    parent_task_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[datetime.date]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    recurrence_pattern: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskTags(BaseModel):
    task_id: int
    tag_id: int
    created_at: Optional[Any]=None


class ReadTaskTags(BaseModel):
    task_id: int
    tag_id: int
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    task_id: Optional[int]=None
    reminder_time: Optional[Any]=None
    type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadReminders(BaseModel):
    task_id: Optional[int]=None
    reminder_time: Optional[Any]=None
    type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTasks(BaseModel):
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    parent_task_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    recurrence_pattern: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    parent_task_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    recurrence_pattern: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    parent_project_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    settings_json: Optional[str]=None
    is_admin: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskTagsTaskId(BaseModel):
    task_id: int = Field(...)
    tag_id: int = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReminders(BaseModel):
    task_id: Optional[int]=None
    reminder_time: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    settings_json: Optional[str]=None
    is_admin: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskTags(BaseModel):
    task_id: int = Field(...)
    tag_id: int = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    user_id: Optional[int]=None
    parent_project_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: int = Field(...)
    task_id: Optional[int]=None
    reminder_time: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_tags_task_id"""
    task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for get_task_tags_task_id"""
    task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
