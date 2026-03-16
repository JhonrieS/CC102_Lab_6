from django.urls import path
from . import views

urlpatterns = [
    # home / employee list (shortcut)
    path('', views.EmpListView.as_view(), name='emp-home'),

    # Employee CRUD
    path('emp/', views.EmpListView.as_view(), name='emp-list'),
    path('emp/<int:pk>/', views.EmpDetailView.as_view(), name='emp-detail'),
    path('emp/new/', views.EmpCreateView.as_view(), name='emp-create'),
    path('emp/<int:pk>/update/', views.EmpUpdateView.as_view(), name='emp-update'),
    path('emp/<int:pk>/delete/', views.EmpDeleteView.as_view(), name='emp-delete'),

    # Dept CRUD
    path('dept/', views.DeptListView.as_view(), name='dept-list'),
    path('dept/<int:pk>/', views.DeptDetailView.as_view(), name='dept-detail'),
    path('dept/new/', views.DeptCreateView.as_view(), name='dept-create'),
    path('dept/<int:pk>/update/', views.DeptUpdateView.as_view(), name='dept-update'),
    path('dept/<int:pk>/delete/', views.DeptDeleteView.as_view(), name='dept-delete'),

    # Project CRUD
    path('project/', views.ProjectListView.as_view(), name='project-list'),
    path('project/<int:pk>/', views.ProjectDetailView.as_view(), name='project-detail'),
    path('project/new/', views.ProjectCreateView.as_view(), name='project-create'),
    path('project/<int:pk>/update/', views.ProjectUpdateView.as_view(), name='project-update'),
    path('project/<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project-delete'),

    # Project Assignment CRUD
    path('assignment/', views.ProjectAssignmentListView.as_view(), name='assignment-list'),
    path('assignment/<int:pk>/', views.ProjectAssignmentDetailView.as_view(), name='assignment-detail'),
    path('assignment/new/', views.ProjectAssignmentCreateView.as_view(), name='assignment-create'),
    path('assignment/<int:pk>/update/', views.ProjectAssignmentUpdateView.as_view(), name='assignment-update'),
    path('assignment/<int:pk>/delete/', views.ProjectAssignmentDeleteView.as_view(), name='assignment-delete'),
]