from marshmallow import fields


class TrimmedString(fields.String):
    """String yang spasi di awal dan akhirnya dibuang sebelum divalidasi."""

    def _deserialize(self, value, attr, data, **kwargs):
        return super()._deserialize(value, attr, data, **kwargs).strip()
