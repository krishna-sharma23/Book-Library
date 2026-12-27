from django.urls import include, path
from . import views

app_name = 'accounts'
urlpatterns = [
    path('login/', views.loadLoginPage, name='login'),
    path('register/', views.loadRegisterPage, name='register'),
    path('login_user/', views.login_user, name='login_user'),
    path('logout/', views.logout_view, name='logout'),
]