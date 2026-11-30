from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("workshops/", views.workshop_list, name="workshop_list"),
    path("workshops/<int:pk>/", views.workshop_detail, name="workshop_detail"),
    path("workshops/create/", views.workshop_create, name="workshop_create"),
    path("workshops/<int:pk>/edit/", views.workshop_update, name="workshop_update"),
    path("workshops/<int:pk>/delete/", views.workshop_delete, name="workshop_delete"),
    path("proposals/new/", views.proposal_create, name="proposal_create"),
    path("accounts/signup/", views.signup, name="signup"),
    path("accounts/login/", auth_views.LoginView.as_view(template_name="events/login.html"), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
]
