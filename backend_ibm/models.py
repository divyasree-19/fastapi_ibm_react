from tortoise import fields, models

class User(models.Model):
    id = fields.IntField(pk=True)
    username = fields.CharField(max_length=255, unique=True)
    api_key = fields.CharField(max_length=255)
    token = fields.CharField(max_length=500, null=True)

    def __str__(self):
        return self.username
