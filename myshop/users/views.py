import json

from rest_auth.models import TokenModel
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.generics import UpdateAPIView, CreateAPIView
from rest_framework.views import APIView

from .serializers import UserSerializer, ProfileSerializer
from .models import Profile, User


class UserRegistrationView(CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    def post(self, request, *args, **kwargs):
        if list(request.data.values()) == ['']:
            request_data = self.request.data.copy()
            res_request_data = json.loads(list(request_data.keys())[0].replace("'",'"'))
            res_request_data['login'] = res_request_data['username']
            serializer = self.get_serializer(data=res_request_data)
            if serializer.is_valid():
                serializer.save()
            return Response(request.data)
        else:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
            return Response(request.data)


class UserLoginView(APIView):
    permission_classes = [AllowAny]
    serializer_class = UserSerializer
    def post(self, request, *args, **kwargs):
        print(request.data)
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            print(serializer.data)
        return Response(serializer.data)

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

