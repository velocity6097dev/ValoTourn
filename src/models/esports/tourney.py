from tortoise import fields, models

class Tourney(models.Model):
    id = fields.IntField(pk=True)
    guild_id = fields.BigIntField()
    tourney_name = fields.CharField(max_length=255)
    role_id = fields.BigIntField(null=True)
    manager_role = fields.BigIntField(null=True)
    
    # Razorpay Payment Fields
    is_paid = fields.BooleanField(default=False)
    entry_fee = fields.IntField(default=0) # Amount in INR

    class Meta:
        table = "tournaments"