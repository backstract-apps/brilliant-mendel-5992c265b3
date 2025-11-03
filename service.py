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


async def get_users1(db: Session):

    user = {}  # Creating new dict

    user["name"] = "rahul"

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"test": user},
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


async def get_users3(db: Session):

    user_list = []  # Creating new list

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"asdasd": user_list},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password

    record_to_be_added = {"name": name, "email": email, "password": password}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    try:
        fruits = ["apple", "banana", "cherry"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    # Add element to the list 'fruits'
    fruits.insert(0, "test1")

    test2 = fruits[1]

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "as": fruits,
            "test2": test2,
            "users_inserted_record": users_inserted_record,
        },
    }
    return res
