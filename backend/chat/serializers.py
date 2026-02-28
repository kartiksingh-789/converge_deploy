from rest_framework import serializers
from .models import Room, Message
from accounts.serializers import UserProfileSerializer

class RoomSerializer(serializers.ModelSerializer):
    created_by_info = UserProfileSerializer(source='created_by', read_only=True)
    
    class Meta:
        model = Room
        fields = ['id', 'name', 'description', 'created_by', 'created_by_info', 'is_private', 'created_at']
        read_only_fields = ['created_by']

class MessageSerializer(serializers.ModelSerializer):
    sender_info = UserProfileSerializer(source='sender', read_only=True)
    
    class Meta:
        model = Message
        fields = ['id', 'room', 'sender', 'sender_info', 'content', 'message_type', 'language', 'timestamp']
        read_only_fields = ['sender']
