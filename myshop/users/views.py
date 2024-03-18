
from rest_auth.models import TokenModel
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.generics import UpdateAPIView, CreateAPIView
from rest_framework.views import APIView

from .serializers import UserSerializer, ProfileSerializer
from .models import Profile, User


class UserRegistrationView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({'token': token.key})

class UserLoginView(APIView):
    permission_classes = (AllowAny,)
    serializer_class = UserSerializer
    token_model = TokenModel

# class UserLogoutView(APIView):
#     permission_classes = [IsAuthenticated]
#     def post(self, request):
#         print(request.headers)
#         token_key = request.auth.key
#         token = Token.objects.get(key=token_key)
#         token.delete()
#
#         return Response({'detail': 'Successfully logged out.'})

class UserProfileAPIView(UpdateAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]
    def get_object(self):
        return self.request.user.profile

