import json
import logging
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model
from chat.models import Room, Message

from urllib.parse import parse_qs
from rest_framework_simplejwt.tokens import AccessToken

logger = logging.getLogger(__name__)

class ChatConsumer(AsyncWebsocketConsumer):
    @database_sync_to_async
    def get_user_from_token(self, token):
        try:
            access_token = AccessToken(token)
            user_id = access_token['user_id']
            return get_user_model().objects.get(id=user_id)
        except Exception:
            return None

    async def connect(self):
        query_string = self.scope['query_string'].decode()
        query_params = parse_qs(query_string)
        token = query_params.get('token', [None])[0]

        if token:
            user = await self.get_user_from_token(token)
            if user:
                self.scope['user'] = user

        self.room_id = self.scope['url_route']['kwargs']['room_id']
        self.room_group_name = f'chat_{self.room_id}'

        if getattr(self.scope.get("user"), "is_anonymous", True):
            logger.warning("Unauthenticated websocket connection attempt.")

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'presence_update',
                'status': 'online',
                'user': getattr(self.scope['user'], 'username', 'Anonymous')
            }
        )

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'presence_update',
                'status': 'offline',
                'user': getattr(self.scope['user'], 'username', 'Anonymous')
            }
        )

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message_type = text_data_json.get('type', 'chat_message')
        
        if message_type == 'typing':
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'typing_event',
                    'user': getattr(self.scope['user'], 'username', 'Anonymous'),
                    'is_typing': text_data_json.get('is_typing', False)
                }
            )
            return

        content = text_data_json.get('message', '')
        msg_type = text_data_json.get('message_type', 'text')
        language = text_data_json.get('language', None)

        if not self.scope["user"].is_anonymous:
            await self.save_message(self.room_id, self.scope["user"], content, msg_type, language)

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': content,
                'message_type': msg_type,
                'language': language,
                'sender': getattr(self.scope['user'], 'username', 'Anonymous')
            }
        )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'chat_message',
            'message': event['message'],
            'message_type': event['message_type'],
            'language': event.get('language'),
            'sender': event['sender'],
        }))

    async def typing_event(self, event):
        await self.send(text_data=json.dumps({
            'type': 'typing',
            'user': event['user'],
            'is_typing': event['is_typing']
        }))

    async def presence_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'presence',
            'user': event['user'],
            'status': event['status']
        }))

    @database_sync_to_async
    def save_message(self, room_id, user, content, msg_type, language):
        room = Room.objects.get(id=room_id)
        Message.objects.create(
            room=room,
            sender=user,
            content=content,
            message_type=msg_type,
            language=language
        )
