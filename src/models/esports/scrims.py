from tortoise import fields, models

class Scrims(models.Model):
    id = fields.IntField(pk=True)
    guild_id = fields.BigIntField()
    channel_id = fields.BigIntField()
    role_id = fields.BigIntField(null=True)
    
    # Razorpay Payment Fields
    is_paid = fields.BooleanField(default=False)
    entry_fee = fields.IntField(default=0) # Amount in INR

    class Meta:
        table = "scrims"