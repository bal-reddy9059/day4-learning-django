from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import TodoViewSet, SignupView, LoginView

router = DefaultRouter()
router.register('todos', TodoViewSet, basename='todos')

urlpatterns = [
    path('auth/signup/', SignupView.as_view()),
    path('auth/login/', LoginView.as_view()),
]

urlpatterns += router.urls
