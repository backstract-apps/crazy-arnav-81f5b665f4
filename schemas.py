from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    name: str
    email: str


class ReadUsers(BaseModel):
    name: str
    email: str
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[int]=None
    product_name: str
    amount: Any
    order_date: Optional[datetime.time]=None


class ReadOrders(BaseModel):
    user_id: Optional[int]=None
    product_name: str
    amount: Any
    order_date: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[int]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[int]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[int]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[int]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True




class PostOrders(BaseModel):
    user_id: Optional[int]=None
    product_name: str = Field(..., max_length=100)
    amount: str = Field(..., max_length=100)
    order_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    product_name: str = Field(..., max_length=100)
    amount: str = Field(..., max_length=100)
    order_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)

    @field_validator('email')
    def validate_email(cls, value: Optional[str]):
        if value is None:
            if False:
                return value
            else:
                raise ValueError("Field 'email' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z0-9._+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'email' does not match regex pattern")
        return value

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
