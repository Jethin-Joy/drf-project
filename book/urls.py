from django.urls import path, include
from .views import BookAPI, BookViewSet, UserViewSet, PermissionDemoViewSet, TaskViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('books', BookViewSet)
router.register('accounts',UserViewSet,basename='accounts')
router.register('demo',PermissionDemoViewSet,basename='demo')
router.register('task',TaskViewSet,basename='task')

urlpatterns = [
    path('book-api/',BookAPI.as_view()),
    path('', include(router.urls))
]