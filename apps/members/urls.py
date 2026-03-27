from django.urls import path
from . import views
app_name = 'members'

urlpatterns = [
    path('', view=views.MemberListView.as_view(), name='member-list'),
    path('create/', view=views.MemberCreateView.as_view(), name='member-create'),
    path('update/<str:email>/', view=views.MemberUpdateView.as_view(), name='member-update'),
    path('deactive/<str:email>/', view=views.MemberDeleteView.as_view(), name='member-delete'),

    path('student-profile/', view=views.StudentProfileView.as_view(), name='student-profile'),
    path('teacher-profile/', view=views.TeacherProfileView.as_view(), name='teacher-profile'),
    path('teacher-profile/<int:pk>/', view=views.TeacherProfileUpdateView.as_view(), name='teacher-profile-update'),
    path('student-profile/<int:pk>/', view=views.StudentProfileUpdateView.as_view(), name='student-profile-update'),

]