from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class LoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    loan_purpose: Optional[str]=None
    term_months: Optional[str]=None
    employment_status: Optional[str]=None
    monthly_income: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    postal_code: Optional[str]=None
    country: Optional[str]=None
    status: Optional[str]=None


class ReadLoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    loan_purpose: Optional[str]=None
    term_months: Optional[str]=None
    employment_status: Optional[str]=None
    monthly_income: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    postal_code: Optional[str]=None
    country: Optional[str]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True

