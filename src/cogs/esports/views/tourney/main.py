import discord
from discord.ui import View, Button
import os

class TourneyRegisterView(View):
    def __init__(self, tourney_id: int, is_paid: bool, entry_fee: int, guild_id: int):
        super().__init__(timeout=None)
        self.tourney_id = tourney_id
        
        domain = os.getenv("DOMAIN_URL", "http://localhost:5000")
        
        if is_paid:
            # Add Razorpay Link Button
            # NOTE: We pass the user_id dynamically when they click, but discord link buttons 
            # can't fetch user ID on click. So we use a hybrid approach:
            # We add a regular button, and when clicked, it replies with an ephemeral payment link.
            btn = Button(
                label=f"Pay ₹{entry_fee} to Register", 
                style=discord.ButtonStyle.primary,
                custom_id=f"tourney_pay_init_{self.tourney_id}",
                emoji="💳"
            )
            btn.callback = self.payment_init_callback
            self.add_item(btn)
        else:
            # Standard Free Register Button
            btn = Button(
                label="Register (Free)", 
                style=discord.ButtonStyle.success,
                custom_id=f"tourney_register_{self.tourney_id}"
            )
            btn.callback = self.free_register_callback
            self.add_item(btn)

    async def payment_init_callback(self, interaction: discord.Interaction):
        # Generate URL specifically for this user
        domain = os.getenv("DOMAIN_URL", "http://localhost:5000")
        # Fetch tourney details from DB using self.tourney_id... (mocked below)
        entry_fee = 100 
        
        url = f"{domain}/checkout?user_id={interaction.user.id}&guild_id={interaction.guild.id}&type=tourney&amount={entry_fee}"
        
        view = View()
        view.add_item(Button(label="Click here to Pay securely", url=url, style=discord.ButtonStyle.link))
        
        await interaction.response.send_message("Please complete your payment via Razorpay to confirm your slot:", view=view, ephemeral=True)

    async def free_register_callback(self, interaction: discord.Interaction):
        # Open your standard SS Verification Modal or Tag check here
        await interaction.response.send_message("Registration modal opening...", ephemeral=True)