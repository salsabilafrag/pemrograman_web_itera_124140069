from marshmallow import Schema, fields, validate

from .fields import TrimmedString


class CategorySchema(Schema):
    id = fields.Integer(dump_only=True)
    name = TrimmedString(required=True, validate=validate.Length(min=3, max=100))
    description = TrimmedString(
        load_default=None, allow_none=True, validate=validate.Length(max=255)
    )
    created_at = fields.DateTime(dump_only=True)


class CategoryDetailSchema(CategorySchema):
    """Dipakai untuk detail kategori: menyertakan daftar bukunya."""

    books = fields.List(fields.Nested("BookSchema", exclude=("category",)), dump_only=True)
