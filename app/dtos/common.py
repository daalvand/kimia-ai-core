from typing import TypeVar, Generic, Dict
from marshmallow import Schema, fields
from pydantic.v1.generics import GenericModel

T = TypeVar("T")

class SuccessResponse(GenericModel, Generic[T]):
    meta: Dict = {}
    data: T

class MetaSchema(Schema):
    pass

class ErrorSchema(Schema):
    message = fields.String()
    errors = fields.Dict()
    code = fields.Integer()
