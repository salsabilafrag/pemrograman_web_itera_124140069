from datetime import date

from marshmallow import Schema, ValidationError, fields, validate, validates

from .fields import TrimmedString

MAX_INT = 2_147_483_647


class BookSchema(Schema):
    id = fields.Integer(dump_only=True)
    title = TrimmedString(required=True, validate=validate.Length(min=1, max=200))
    author = TrimmedString(required=True, validate=validate.Length(min=3, max=100))
    isbn = TrimmedString(
        required=True,
        validate=validate.Regexp(r"^[0-9]{13}\Z", error="ISBN harus 13 digit angka."),
    )
    year = fields.Integer(required=True, strict=True)
    stock = fields.Integer(
        load_default=0, strict=True, validate=validate.Range(min=0, max=MAX_INT)
    )
    category_id = fields.Integer(
        required=True, strict=True, validate=validate.Range(min=1, max=MAX_INT)
    )
    category = fields.Nested("CategorySchema", only=("id", "name"), dump_only=True)
    created_at = fields.DateTime(dump_only=True)

    @validates("year")
    def validate_year(self, value, **kwargs):
        current_year = date.today().year
        if not 1450 <= value <= current_year:
            raise ValidationError(f"Tahun harus antara 1450 dan {current_year}.")
