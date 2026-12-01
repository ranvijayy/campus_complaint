from django.urls import path
from . import views

urlpatterns = [
    path("register/",views.register, name="register"),
    path("login/",views.student_login, name="login"),
    path("logout/",views.student_logout, name="logout"),
    path("complain/",views.complain_raise, name="complain"),
    path("view_complain/",views.view_complain, name="view_complain"),
    path("view_complain/<int:pk>/",views.view_complain, name="view_complain-id"),
    path("edit-complain/<int:pk>/",views.edit_complain, name="edit-complain"),
    path("delete_complain/<int:pk>/",views.delete_complain, name="complain-delete"),
    path("resolved/",views.resolved_complain, name="resolved"),
    path("admin-complain/",views.view_comlain_admin, name="admin-complain"),
    path("admin-edit-complain/<int:pk>/",views.edit_complain_admin, name="admin-edit-complain"),
    path("admin-complain-pending/",views.admin_pending_complain, name="pending"),
    path("profile/",views.profile_view, name="profile"),
    path("edit-profile/", views.edit_profile_view , name="edit-profile"),
    path('admin-login/', views.admin_login, name='admin-login'),
    path("password-change/", views.change_password , name="change_password")
]
