import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings.settings')
django.setup()

from django.contrib.auth import get_user_model
from chat.models import Room, Message

User = get_user_model()

def populate():
    # Clear existing data
    User.objects.all().delete()
    Room.objects.all().delete()
    Message.objects.all().delete()

    print("Creating demo users...")
    admin = User.objects.create_user(username='admin', email='admin@example.com', password='password123', role='admin')
    user1 = User.objects.create_user(username='dev_alice', email='alice@example.com', password='password123', role='member')
    user2 = User.objects.create_user(username='dev_bob', email='bob@example.com', password='password123', role='member')
    
    # Create AI User
    ai = User.objects.create_user(username='CodeAssistant', email='ai@example.com', password='password123', role='member', avatar='https://ui-avatars.com/api/?name=AI&background=0D8ABC&color=fff')
    
    print("Creating rooms...")
    room1 = Room.objects.create(name='General Tech Talk', description='General discussion for the hackathon.', created_by=admin)
    room2 = Room.objects.create(name='Python Debugging', description='Help with Python', created_by=user1)
    
    print("Creating demo messages...")
    Message.objects.create(room=room1, sender=admin, content='Welcome to the developer chat!', message_type='text')
    Message.objects.create(room=room1, sender=user1, content='Hello! Excited for the hackathon.', message_type='text')
    
    Message.objects.create(room=room2, sender=user1, content='Can someone help me with a Django exception?', message_type='text')
    
    code_snippet = "def hello_world():\n    print('Hello World!')"
    Message.objects.create(room=room2, sender=user2, content=code_snippet, message_type='code', language='python')
    
    Message.objects.create(room=room2, sender=ai, content='The function `hello_world` prints a string literal to stdout. It looks correct and valid Python code.', message_type='ai')

    print("Demo data successfully created.")

if __name__ == '__main__':
    populate()
