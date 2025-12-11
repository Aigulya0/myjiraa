from django.urls import path, include
from . import views
from rest_framework import routers
from .api_views import TaskViewSet, CommentViewSet
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# DRF Router
router = routers.DefaultRouter()
router.register(r'api/tasks', TaskViewSet)
router.register(r'api/comments', CommentViewSet)

# Swagger
schema_view = get_schema_view(
   openapi.Info(
      title="MyJira API",
      default_version='v1',
      description="API для Kanban проекта",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Kanban страницы
    path('', views.index, name='index'),
    path('task/<int:pk>/', views.task_detail, name='task_detail'),
    path('task/create/', views.task_create, name='task_create'),
    path('update_status/', views.update_status, name='update_status'),

    # DRF API
    path('', include(router.urls)),

    # Swagger
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
