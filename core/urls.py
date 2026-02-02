from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .forms import BootstrapLoginForm
urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('login/', auth_views.LoginView.as_view(
        template_name='login.html'
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('courses/', views.my_courses, name='my_courses'),
    path('courses/<int:course_id>/subjects/', views.subjects, name='subjects'),
    path('subjects/<int:subject_id>/units/', views.units, name='units'),

    path('units/<int:unit_id>/', views.unit_detail, name='unit_detail'),
    path('units/<int:unit_id>/recordings/', views.unit_recordings, name='unit_recordings'),
    path('units/<int:unit_id>/materials/', views.unit_materials, name='unit_materials'),
    path('units/<int:unit_id>/tests/', views.unit_tests, name='unit_tests'),

    path('tests/<int:test_id>/', views.take_test, name='take_test'),
    path('tests/result/<int:test_id>/', views.test_result, name='test_result'),
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login.html',
            authentication_form=BootstrapLoginForm
        ),
        name='login'
    ),
]



