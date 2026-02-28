from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    RegisterView, UserProfileView,
    RoomListCreateView, JoinRoomView, RoomMessagesView,
    AIRespondView, IntegrityAnalyzeView
)

urlpatterns = [
    # Auth
    path('auth/register', RegisterView.as_view(), name='register'),
    path('auth/login', TokenObtainPairView.as_view(), name='login'),
    path('auth/refresh', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/profile', UserProfileView.as_view(), name='profile'),
    
    # Rooms
    path('rooms', RoomListCreateView.as_view(), name='rooms-list-create'),
    path('rooms/create', RoomListCreateView.as_view(), name='rooms-create'), # aliased list-create
    path('rooms/join/<int:room_id>', JoinRoomView.as_view(), name='rooms-join'),
    path('rooms/<int:room_id>/messages', RoomMessagesView.as_view(), name='rooms-messages'),
    
    # AI and Integrity
    path('ai/respond', AIRespondView.as_view(), name='ai-respond'),
    path('integrity/analyze', IntegrityAnalyzeView.as_view(), name='integrity-analyze'),
]
