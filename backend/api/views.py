from rest_framework import generics, status, views
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404

from accounts.serializers import UserRegistrationSerializer, UserProfileSerializer
from chat.models import Room, Message
from chat.serializers import RoomSerializer, MessageSerializer

from services.ai_service import AIService
from services.integrity_service import IntegrityService

class RegisterView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = UserRegistrationSerializer

class UserProfileView(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = UserProfileSerializer

    def get_object(self):
        return self.request.user

class RoomListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Room.objects.all()
    serializer_class = RoomSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class JoinRoomView(views.APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, room_id):
        # In a real app, you might have a many-to-many 'members' field. 
        # For now, just verifying the room exists and returning success.
        room = get_object_or_404(Room, id=room_id)
        if room.is_private and room.created_by != request.user:
            return Response({"error": "Cannot join private room"}, status=status.HTTP_403_FORBIDDEN)
        return Response({"message": f"Successfully joined {room.name}"}, status=status.HTTP_200_OK)

class RoomMessagesView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = MessageSerializer

    def get_queryset(self):
        room_id = self.kwargs['room_id']
        return Message.objects.filter(room_id=room_id).order_by('timestamp')

class AIRespondView(views.APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        prompt = request.data.get('prompt')
        room_id = request.data.get('room_id')
        
        if not prompt or not room_id:
            return Response({"error": "prompt and room_id required"}, status=status.HTTP_400_BAD_REQUEST)
        
        # In a real application, context from previous messages would be fetched here
        ai_reply = AIService.generate_response(prompt)
        
        # We can also save this ai_reply directly as a message if the AI acts as a user
        # For simplicity, returning the payload for the frontend or WebSocket to handle
        
        return Response(ai_reply, status=status.HTTP_200_OK)

class IntegrityAnalyzeView(views.APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        code_text = request.data.get('code_text')
        if not code_text:
            return Response({"error": "code_text required"}, status=status.HTTP_400_BAD_REQUEST)
            
        result = IntegrityService.analyze_code(code_text)
        return Response(result, status=status.HTTP_200_OK)
