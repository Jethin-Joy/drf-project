from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet, ViewSet
from rest_framework_simplejwt.tokens import RefreshToken
from .serilalizers import Bookserializer, UserRegisterSerializer, LoginSerializer, TaskSerializer
from .models import Book, Task
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAuthenticatedOrReadOnly, IsAdminUser
from .permissions import IsOwnerOrReadOnly, IsOwnerOrAdmin
# Create your views here.

class TaskViewSet(ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated,IsOwnerOrReadOnly]

def perform_create(self, serializer):
    serializer.save(owner = self.request.user)

def get_permissions(self):
    if self.action == 'destroy':
        return [IsAuthenticated(),IsOwnerOrAdmin()]
    return super().get_permissions()

def generate_token(user):
    refresh = RefreshToken.for_user(user)
    print(str(refresh))
    print(str(refresh.access_token))
    return{
        "refresh":str(refresh),
        'access':str(refresh.access_token)
    }

class BookAPI(APIView):
    def get(self, request):
        books = Book.objects.all()
        serializer = Bookserializer(books,many=True)
        return Response(serializer.data)
    def post(self,request):
        serializer = Bookserializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            print(serializer.data)
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = Bookserializer


class UserViewSet(ViewSet):
    @action(methods=['post'],detail=False)
    def register(self,request):
        serializer = UserRegisterSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message':'User register successfully'},status=status.HTTP_201_CREATED)
        return Response(
                serializer.errors, status=status.HTTP_400_BAD_REQUEST
            )

    @action(methods=['post'],detail=False)
    def login(self, request):
        serializer = LoginSerializer(data = request.data)
        if serializer.is_valid():
            print(serializer.validated_data)
            tokens = generate_token(serializer.validated_data['user'])
            return Response({
                                'message':'success',
                                'refresh':tokens['refresh'],
                                'access':tokens['access']
                             })
        return Response({'error':serializer.errors},status=status.HTTP_401_UNAUTHORIZED)

    @action(methods=['get'],detail=False, permission_classes=[IsAuthenticated])
    def me(self,request):
        user = request.user
        return Response({
            'message':'Hello',
            'email':user.email,
            'username':user.username
        })
    @action(methods=['post'],detail=False,permission_classes=[IsAuthenticated])
    def logout(self,request):
        refresh = request.data['refresh']
        token = RefreshToken(refresh)
        token.blacklist()
        return Response({'message':'Logged out successfully'})

class PermissionDemoViewSet(ViewSet):
    @action(methods=['get'],detail=False,permission_classes = [AllowAny])
    def open_route(self, request):
        return Response({'message':'This is an open end point'})


    @action(methods=['get'],detail=False,permission_classes = [IsAuthenticated])
    def only_logged_in(self, request):
        return Response({'message':'This is an open end point which open only to authenticated users.'})


    @action(methods=['get'],detail=False,permission_classes = [IsAuthenticatedOrReadOnly])
    def read_or_write(self, request):
        if request.method == 'GET':
            return Response({'message':'This is an open end point'})
        return Response({'message':'This is an end point which only to authenticated users'})


    @action(methods=['get'],detail=False,permission_classes = [IsAdminUser])
    def only_admin(self, request):
        return Response({'message':'This is an open end point which is open only to admin users'})

#   "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc5NjcxNjc3NywiaWF0IjoxNzk2NjMwMzc3LCJqdGkiOiI1MjA2ZjE2YzUwNzU0ZDAxODY5ZTZkMDk1YmNkNmIzNiIsInVzZXJfaWQiOiIxIn0.2l2oH6ISgCOjjw0Q1s_HdeBxW1dHZ_9zES5c3mH-uMw",
#   "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzk2NjMwNjc3LCJpYXQiOjE3OTY2MzAzNzcsImp0aSI6IjgzNDcwNzBmYjVmYzQyNjFhMTQ0NmUzNDBmZDczMmRiIiwidXNlcl9pZCI6IjEifQ.WSCjjJeeb2cR4OGyLwnl1tq0dx71bphu4wjYudBG5Lg"