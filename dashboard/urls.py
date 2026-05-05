from django.urls import path
from . import views

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('admin-dashboard/', views.AdminDashboardView.as_view(), name='admin-dashboard'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('subject/add/', views.SubjectCreateView.as_view(), name='subject-add'),
    path('subject/<int:pk>/', views.SubjectDetailView.as_view(), name='subject-detail'),
    path('topic/<int:pk>/', views.TopicDetailView.as_view(), name='topic-detail'),
    path('topic/add/', views.TopicCreateView.as_view(), name='topic-add'),
    path('topic/<int:pk>/edit/', views.TopicUpdateView.as_view(), name='topic-edit'),
    path('topic/<int:pk>/delete/', views.TopicDeleteView.as_view(), name='topic-delete'),
    path('subtask/add/', views.SubTaskCreateView.as_view(), name='subtask-add'),
    path('subtask/<int:pk>/complete/', views.SubTaskCompleteView.as_view(), name='subtask-complete'),
]
