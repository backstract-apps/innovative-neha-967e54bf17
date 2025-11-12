from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None


class ReadRoles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    role_id: Optional[int]=None
    client_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_internal_staff: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    client_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_internal_staff: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Clients(BaseModel):
    contact_user_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadClients(BaseModel):
    contact_user_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    client_id: Optional[int]=None
    project_manager_id: Optional[int]=None
    name: Optional[str]=None
    trade_show_name: Optional[str]=None
    budget: Optional[float]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadProjects(BaseModel):
    client_id: Optional[int]=None
    project_manager_id: Optional[int]=None
    name: Optional[str]=None
    trade_show_name: Optional[str]=None
    budget: Optional[float]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    project_id: Optional[int]=None
    assigned_to_id: Optional[int]=None
    creator_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    is_client_visible: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadTasks(BaseModel):
    project_id: Optional[int]=None
    assigned_to_id: Optional[int]=None
    creator_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    is_client_visible: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Files(BaseModel):
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    version: Optional[int]=None
    is_approved: Optional[int]=None
    created_at: Optional[Any]=None


class ReadFiles(BaseModel):
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    version: Optional[int]=None
    is_approved: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    file_id: Optional[int]=None
    content: Optional[str]=None
    is_internal: Optional[int]=None
    created_at: Optional[Any]=None


class ReadComments(BaseModel):
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    file_id: Optional[int]=None
    content: Optional[str]=None
    is_internal: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ApprovalWorkflows(BaseModel):
    file_id: Optional[int]=None
    approver_id: Optional[int]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    approval_date: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadApprovalWorkflows(BaseModel):
    file_id: Optional[int]=None
    approver_id: Optional[int]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    approval_date: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTasks(BaseModel):
    project_id: Optional[int]=None
    assigned_to_id: Optional[int]=None
    creator_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    is_client_visible: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostApprovalWorkflows(BaseModel):
    file_id: Optional[int]=None
    approver_id: Optional[int]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    approval_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    file_id: Optional[int]=None
    content: Optional[str]=None
    is_internal: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    file_id: Optional[int]=None
    content: Optional[str]=None
    is_internal: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFiles(BaseModel):
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    version: Optional[int]=None
    is_approved: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFilesId(BaseModel):
    id: Optional[int]=None
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    version: Optional[int]=None
    is_approved: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    client_id: Optional[int]=None
    project_manager_id: Optional[int]=None
    name: Optional[str]=None
    trade_show_name: Optional[str]=None
    budget: Optional[Any]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Optional[int]=None
    client_id: Optional[int]=None
    project_manager_id: Optional[int]=None
    name: Optional[str]=None
    trade_show_name: Optional[str]=None
    budget: Optional[Any]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostClients(BaseModel):
    contact_user_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsId(BaseModel):
    id: Optional[int]=None
    contact_user_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutApprovalWorkflowsId(BaseModel):
    id: Optional[int]=None
    file_id: Optional[int]=None
    approver_id: Optional[int]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    approval_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Optional[int]=None
    project_id: Optional[int]=None
    assigned_to_id: Optional[int]=None
    creator_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    is_client_visible: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    client_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_internal_staff: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role_id: Optional[int]=None
    client_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_internal_staff: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

