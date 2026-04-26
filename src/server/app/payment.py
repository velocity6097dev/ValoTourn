import os
import razorpay
from quart import Quart, request, render_template, jsonify

app = Quart(__name__, template_folder='../templates')

razorpay_client = razorpay.Client(
    auth=(os.getenv("RAZORPAY_KEY_ID"), os.getenv("RAZORPAY_KEY_SECRET"))
)

@app.route('/checkout', methods=['GET'])
async def checkout():
    user_id = request.args.get('user_id')
    guild_id = request.args.get('guild_id')
    payment_type = request.args.get('type') # 'tourney', 'scrims', 'premium'
    amount = int(request.args.get('amount', 0))

    if amount <= 0:
        return "Invalid amount specified.", 400

    order_data = {
        "amount": amount * 100, # Convert to paise
        "currency": "INR",
        "receipt": f"rcpt_{user_id}_{payment_type}",
        "notes": {
            "user_id": user_id,
            "guild_id": guild_id,
            "type": payment_type
        }
    }

    try:
        order = razorpay_client.order.create(data=order_data)
        return await render_template(
            'razorpay.html', 
            order_id=order['id'], 
            amount=order['amount'],
            key_id=os.getenv("RAZORPAY_KEY_ID"),
            user_id=user_id,
            bot_domain=os.getenv("DOMAIN_URL")
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/razorpay-webhook', methods=['POST'])
async def razorpay_webhook():
    webhook_secret = os.getenv("RAZORPAY_WEBHOOK_SECRET")
    webhook_signature = request.headers.get('X-Razorpay-Signature')
    payload = await request.get_data()

    try:
        razorpay_client.utility.verify_webhook_signature(payload.decode('utf-8'), webhook_signature, webhook_secret)
        data = await request.json
        event = data.get('event')
        
        if event == 'payment.captured':
            notes = data['payload']['payment']['entity'].get('notes', {})
            user_id = int(notes.get('user_id'))
            guild_id = int(notes.get('guild_id'))
            payment_type = notes.get('type')
            
            # --- DATABASE / DISCORD UPDATE LOGIC ---
            print(f"Payment received! Type: {payment_type}, User: {user_id}")
            bot = app.bot
            guild = bot.get_guild(guild_id)
            if guild:
                member = guild.get_member(user_id)
                # Assign role or insert to DB based on payment_type here
                # Example: await member.add_roles(registered_role)

        return jsonify({"status": "success"}), 200

    except razorpay.errors.SignatureVerificationError:
        return jsonify({"error": "Invalid signature"}), 400