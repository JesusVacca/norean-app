from django.urls import path
from . import views
app_name = 'classrooms'

urlpatterns = [
    path('', views.ClassroomListView.as_view(), name='classrooms-list'),
    path('create/', views.ClassRoomCreateView.as_view(), name='classroom-create'),
    path('update/<int:pk>/', views.ClassRoomUpdateView.as_view(), name='classroom-update'),
]