from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    project_id: int = raw_data.project_id
    assigned_to_id: int = raw_data.assigned_to_id
    creator_id: int = raw_data.creator_id
    title: str = raw_data.title
    priority: str = raw_data.priority
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    status: str = raw_data.status
    is_client_visible: int = raw_data.is_client_visible
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "due_date": due_date,
        "priority": priority,
        "created_at": created_at,
        "creator_id": creator_id,
        "project_id": project_id,
        "updated_at": updated_at,
        "assigned_to_id": assigned_to_id,
        "is_client_visible": is_client_visible,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_approval_workflows(db: Session):

    query = db.query(models.ApprovalWorkflows)

    approval_workflows_all = query.all()
    approval_workflows_all = (
        [new_data.to_dict() for new_data in approval_workflows_all]
        if approval_workflows_all
        else approval_workflows_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"approval_workflows_all": approval_workflows_all},
    }
    return res


async def post_approval_workflows(db: Session, raw_data: schemas.PostApprovalWorkflows):
    file_id: int = raw_data.file_id
    approver_id: int = raw_data.approver_id
    status: str = raw_data.status
    notes: str = raw_data.notes
    approval_date: str = convert_to_datetime(raw_data.approval_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "notes": notes,
        "status": status,
        "file_id": file_id,
        "created_at": created_at,
        "approver_id": approver_id,
        "approval_date": approval_date,
    }
    new_approval_workflows = models.ApprovalWorkflows(**record_to_be_added)
    db.add(new_approval_workflows)
    db.commit()
    db.refresh(new_approval_workflows)
    approval_workflows_inserted_record = new_approval_workflows.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "approval_workflows_inserted_record": approval_workflows_inserted_record
        },
    }
    return res


async def get_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    comments_one = query.first()

    comments_one = (
        (
            comments_one.to_dict()
            if hasattr(comments_one, "to_dict")
            else vars(comments_one)
        )
        if comments_one
        else comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_one": comments_one},
    }
    return res


async def post_comments(db: Session, raw_data: schemas.PostComments):
    user_id: int = raw_data.user_id
    project_id: int = raw_data.project_id
    task_id: int = raw_data.task_id
    file_id: int = raw_data.file_id
    content: str = raw_data.content
    is_internal: int = raw_data.is_internal
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "content": content,
        "file_id": file_id,
        "task_id": task_id,
        "user_id": user_id,
        "created_at": created_at,
        "project_id": project_id,
        "is_internal": is_internal,
    }
    new_comments = models.Comments(**record_to_be_added)
    db.add(new_comments)
    db.commit()
    db.refresh(new_comments)
    comments_inserted_record = new_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_inserted_record": comments_inserted_record},
    }
    return res


async def put_comments_id(db: Session, raw_data: schemas.PutCommentsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    project_id: int = raw_data.project_id
    task_id: int = raw_data.task_id
    file_id: int = raw_data.file_id
    content: str = raw_data.content
    is_internal: int = raw_data.is_internal
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))
    comments_edited_record = query.first()

    if comments_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "file_id": file_id,
            "task_id": task_id,
            "user_id": user_id,
            "created_at": created_at,
            "project_id": project_id,
            "is_internal": is_internal,
        }.items():
            setattr(comments_edited_record, key, value)

        db.commit()
        db.refresh(comments_edited_record)

        comments_edited_record = (
            comments_edited_record.to_dict()
            if hasattr(comments_edited_record, "to_dict")
            else vars(comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_edited_record": comments_edited_record},
    }
    return res


async def get_approval_workflows_id(db: Session, id: int):

    query = db.query(models.ApprovalWorkflows)
    query = query.filter(and_(models.ApprovalWorkflows.id == id))

    approval_workflows_one = query.first()

    approval_workflows_one = (
        (
            approval_workflows_one.to_dict()
            if hasattr(approval_workflows_one, "to_dict")
            else vars(approval_workflows_one)
        )
        if approval_workflows_one
        else approval_workflows_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"approval_workflows_one": approval_workflows_one},
    }
    return res


async def get_files_id(db: Session, id: int):

    query = db.query(models.Files)
    query = query.filter(and_(models.Files.id == id))

    files_one = query.first()

    files_one = (
        (files_one.to_dict() if hasattr(files_one, "to_dict") else vars(files_one))
        if files_one
        else files_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"files_one": files_one},
    }
    return res


async def post_files(db: Session, raw_data: schemas.PostFiles):
    project_id: int = raw_data.project_id
    task_id: int = raw_data.task_id
    uploader_id: int = raw_data.uploader_id
    file_name: str = raw_data.file_name
    file_path: str = raw_data.file_path
    file_type: str = raw_data.file_type
    version: int = raw_data.version
    is_approved: int = raw_data.is_approved
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "task_id": task_id,
        "version": version,
        "file_name": file_name,
        "file_path": file_path,
        "file_type": file_type,
        "created_at": created_at,
        "project_id": project_id,
        "is_approved": is_approved,
        "uploader_id": uploader_id,
    }
    new_files = models.Files(**record_to_be_added)
    db.add(new_files)
    db.commit()
    db.refresh(new_files)
    files_inserted_record = new_files.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"files_inserted_record": files_inserted_record},
    }
    return res


async def put_files_id(db: Session, raw_data: schemas.PutFilesId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    task_id: int = raw_data.task_id
    uploader_id: int = raw_data.uploader_id
    file_name: str = raw_data.file_name
    file_path: str = raw_data.file_path
    file_type: str = raw_data.file_type
    version: int = raw_data.version
    is_approved: int = raw_data.is_approved
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Files)
    query = query.filter(and_(models.Files.id == id))
    files_edited_record = query.first()

    if files_edited_record:
        for key, value in {
            "id": id,
            "task_id": task_id,
            "version": version,
            "file_name": file_name,
            "file_path": file_path,
            "file_type": file_type,
            "created_at": created_at,
            "project_id": project_id,
            "is_approved": is_approved,
            "uploader_id": uploader_id,
        }.items():
            setattr(files_edited_record, key, value)

        db.commit()
        db.refresh(files_edited_record)

        files_edited_record = (
            files_edited_record.to_dict()
            if hasattr(files_edited_record, "to_dict")
            else vars(files_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"files_edited_record": files_edited_record},
    }
    return res


async def delete_files_id(db: Session, id: int):

    query = db.query(models.Files)
    query = query.filter(and_(models.Files.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        files_deleted = record_to_delete.to_dict()
    else:
        files_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"files_deleted": files_deleted},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    client_id: int = raw_data.client_id
    project_manager_id: int = raw_data.project_manager_id
    name: str = raw_data.name
    trade_show_name: str = raw_data.trade_show_name
    budget: float = raw_data.budget
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "budget": budget,
        "status": status,
        "due_date": due_date,
        "client_id": client_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "trade_show_name": trade_show_name,
        "project_manager_id": project_manager_id,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    client_id: int = raw_data.client_id
    project_manager_id: int = raw_data.project_manager_id
    name: str = raw_data.name
    trade_show_name: str = raw_data.trade_show_name
    budget: float = raw_data.budget
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "budget": budget,
            "status": status,
            "due_date": due_date,
            "client_id": client_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "trade_show_name": trade_show_name,
            "project_manager_id": project_manager_id,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def get_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    clients_one = query.first()

    clients_one = (
        (
            clients_one.to_dict()
            if hasattr(clients_one, "to_dict")
            else vars(clients_one)
        )
        if clients_one
        else clients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_one": clients_one},
    }
    return res


async def post_clients(db: Session, raw_data: schemas.PostClients):
    contact_user_id: int = raw_data.contact_user_id
    name: str = raw_data.name
    industry: str = raw_data.industry
    address: str = raw_data.address
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "status": status,
        "address": address,
        "industry": industry,
        "created_at": created_at,
        "updated_at": updated_at,
        "contact_user_id": contact_user_id,
    }
    new_clients = models.Clients(**record_to_be_added)
    db.add(new_clients)
    db.commit()
    db.refresh(new_clients)
    clients_inserted_record = new_clients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_inserted_record": clients_inserted_record},
    }
    return res


async def put_clients_id(db: Session, raw_data: schemas.PutClientsId):
    id: int = raw_data.id
    contact_user_id: int = raw_data.contact_user_id
    name: str = raw_data.name
    industry: str = raw_data.industry
    address: str = raw_data.address
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))
    clients_edited_record = query.first()

    if clients_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "address": address,
            "industry": industry,
            "created_at": created_at,
            "updated_at": updated_at,
            "contact_user_id": contact_user_id,
        }.items():
            setattr(clients_edited_record, key, value)

        db.commit()
        db.refresh(clients_edited_record)

        clients_edited_record = (
            clients_edited_record.to_dict()
            if hasattr(clients_edited_record, "to_dict")
            else vars(clients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_edited_record": clients_edited_record},
    }
    return res


async def delete_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clients_deleted = record_to_delete.to_dict()
    else:
        clients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_deleted": clients_deleted},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def delete_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        comments_deleted = record_to_delete.to_dict()
    else:
        comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_deleted": comments_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def put_approval_workflows_id(
    db: Session, raw_data: schemas.PutApprovalWorkflowsId
):
    id: int = raw_data.id
    file_id: int = raw_data.file_id
    approver_id: int = raw_data.approver_id
    status: str = raw_data.status
    notes: str = raw_data.notes
    approval_date: str = convert_to_datetime(raw_data.approval_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ApprovalWorkflows)
    query = query.filter(and_(models.ApprovalWorkflows.id == id))
    approval_workflows_edited_record = query.first()

    if approval_workflows_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "status": status,
            "file_id": file_id,
            "created_at": created_at,
            "approver_id": approver_id,
            "approval_date": approval_date,
        }.items():
            setattr(approval_workflows_edited_record, key, value)

        db.commit()
        db.refresh(approval_workflows_edited_record)

        approval_workflows_edited_record = (
            approval_workflows_edited_record.to_dict()
            if hasattr(approval_workflows_edited_record, "to_dict")
            else vars(approval_workflows_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"approval_workflows_edited_record": approval_workflows_edited_record},
    }
    return res


async def delete_approval_workflows_id(db: Session, id: int):

    query = db.query(models.ApprovalWorkflows)
    query = query.filter(and_(models.ApprovalWorkflows.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        approval_workflows_deleted = record_to_delete.to_dict()
    else:
        approval_workflows_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"approval_workflows_deleted": approval_workflows_deleted},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    assigned_to_id: int = raw_data.assigned_to_id
    creator_id: int = raw_data.creator_id
    title: str = raw_data.title
    priority: str = raw_data.priority
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    status: str = raw_data.status
    is_client_visible: int = raw_data.is_client_visible
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "due_date": due_date,
            "priority": priority,
            "created_at": created_at,
            "creator_id": creator_id,
            "project_id": project_id,
            "updated_at": updated_at,
            "assigned_to_id": assigned_to_id,
            "is_client_visible": is_client_visible,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def get_files(db: Session):

    query = db.query(models.Files)

    files_all = query.all()
    files_all = (
        [new_data.to_dict() for new_data in files_all] if files_all else files_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"files_all": files_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    client_id: int = raw_data.client_id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    is_internal_staff: int = raw_data.is_internal_staff
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "status": status,
        "role_id": role_id,
        "client_id": client_id,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "password_hash": password_hash,
        "is_internal_staff": is_internal_staff,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    client_id: int = raw_data.client_id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    is_internal_staff: int = raw_data.is_internal_staff
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "role_id": role_id,
            "client_id": client_id,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "password_hash": password_hash,
            "is_internal_staff": is_internal_staff,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_clients(db: Session):

    query = db.query(models.Clients)

    clients_all = query.all()
    clients_all = (
        [new_data.to_dict() for new_data in clients_all] if clients_all else clients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_all": clients_all},
    }
    return res


async def get_comments(db: Session):

    query = db.query(models.Comments)

    comments_all = query.all()
    comments_all = (
        [new_data.to_dict() for new_data in comments_all]
        if comments_all
        else comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_all": comments_all},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res
