from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('login/', auth_views.LoginView.as_view(
        template_name='login.html'
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('recordings/', views.recordings, name='recordings'),
    path('materials/', views.materials, name='materials'),
    path('tests/', views.tests, name='tests'),
    path('tests/<int:test_id>/', views.take_test, name='take_test'),
    path('tests/result/<int:test_id>/', views.test_result, name='test_result'),




]
