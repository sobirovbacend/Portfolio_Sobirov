from .views import *
from django.urls import path


urlpatterns = [
    path('', index, name='index'),
    path('about/',about, name='about'),
    path('resume/',resume, name='resume'),
    path('services/',services, name='services'),
    path('portfolio/',portfolio, name='portfolio'),
    path('contact/',contact, name='contact'),

    path('adminuser/', adminUserPage, name='adminUser'),
    # path('download-resume/', download_resume, name='download_resume'),
    path('login/', loginPage, name='login'),
    path('logout/', logoutUser, name='logout'),
    path('updatehome/', update_home_m1, name='update_home_m1'),

    path('updateabout/', update_about_m1, name='update_about_m1'),
]
