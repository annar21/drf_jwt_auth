from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import UserSerializer, generate_tokens, LoginSerializer
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from .models import User

@api_view(["POST"])
def register(req):
    user_sr = UserSerializer(data=req.data)
    if user_sr.is_valid(raise_exception=True):
        tokens = generate_tokens(user_sr.save())
        return Response(tokens, status=status.HTTP_200_OK)

    return Response({"error": user_sr.errors}, status=status.HTTP_400_BAD_REQUEST)

@api_view(["POST"])
def login(req):
    user_sr = LoginSerializer(data=req.data)
    if user_sr.is_valid():
        tokens = generate_tokens(user_sr.validated_data) 
        return Response(tokens, status=status.HTTP_200_OK)    
    
    return Response({'error': user_sr.errors}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def refresh(request):
    refresh_token = request.data.get('refresh')
    if not refresh_token:
        return Response({'error': 'Refresh token is required!'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        old_refresh = RefreshToken(refresh_token)
        user_id = old_refresh['user_id'] 
        user = User.objects.get(id=user_id)
        new_tokens = generate_tokens(user)
        return Response(new_tokens, status=status.HTTP_200_OK) 
    except TokenError as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
