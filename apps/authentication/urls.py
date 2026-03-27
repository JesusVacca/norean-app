from django.urls import path
from . import views
app_name = 'authentication'
urlpatterns = [
    path('', view=views.LoginView.as_view(), name='login'),
    path('logout/', view=views.LogoutView.as_view(), name='logout'),
    path('my-profile/', view=views.ProfileView.as_view(), name='my-profile'),
    path('my-profile/update/<int:pk>/', view=views.ProfileUpdateView.as_view(), name='my-profile-update'),
]