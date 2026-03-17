import firebase_admin
from firebase_admin import messaging

firebase_admin.initialize_app()

def send_welcome_notification(user):
    # ...send notification logic...
    pass

def send_order_notification(order):
    # ...send notification logic...
    pass

def send_push_notification(token, title, body):
    message = messaging.Message(
        notification=messaging.Notification(
            title=title,
            body=body
        ),
        token=token
    )
    messaging.send(message)
