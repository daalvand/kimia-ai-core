from marshmallow import Schema, fields
from app.dtos.common import MetaSchema


class EmbedIn(Schema):
    texts = fields.List(fields.Str(), required=True)


class EmbedOut(Schema):
    ids = fields.List(fields.Str(), required=True)
    embeddings = fields.List(fields.List(fields.Float()), required=True)


class QueryIn(Schema):
    text = fields.Str(required=True)
    top_k = fields.Int(missing=5)


class QueryOut(Schema):
    ids = fields.List(fields.Str(), required=True)
    distances = fields.List(fields.Float(), required=True)
    metadatas = fields.List(fields.Dict(), required=True)


class EmbedResponse(Schema):
    meta = fields.Nested(MetaSchema)
    data = fields.Nested(EmbedOut)


class QueryResponse(Schema):
    meta = fields.Nested(MetaSchema)
    data = fields.Nested(QueryOut)
