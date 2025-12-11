from .views import *
from django.urls import path

urlpatterns = [
    path('', index, name='index'),
    path('about/', about_page, name='about'),
    path('portfolio/', portfolio, name='portfolio'),
    path('contact/', contact, name='contact'),

    # path("contact/", contact_view, name="contact"),

    path('adminuser/', adminUserPage, name='adminUser'),
    # path('download-resume/', download_resume, name='download_resume'),
    path('login/', loginPage, name='login'),
    path('logout/', logoutUser, name='logout'),
    path('updatehome/', update_home_m1, name='update_home_m1'),

    path('updateabout/', update_about_m1, name='update_about_m1'),
    # path('update_about_Service/',update_about_Service, name='update_about_Service'),
    # urls.py

    path("admin/services/", service_admin_page, name="service_admin_page"),
    path("admin/services/create/", create_service, name="create_service"),
    path("admin/services/update/<int:id>/", update_service, name="update_service"),
    path("admin/services/delete/<int:id>/", delete_service, name="delete_service"),
    path("admin/services/", service_admin_page, name="service_admin_page"),

    path('timeline_admin_page/', timeline_admin_page, name='timeline_admin_page'),
    path("admin/timeline/create/", create_timeline, name="create_timeline"),
    path("admin/timeline/update/<int:id>/", update_timeline, name="update_timeline"),
    path("admin/timeline/delete/<int:id>/", delete_timeline, name="delete_timeline"),

    path("admin/skills/", skills_admin_page, name="skills_admin_page"),
    path("admin/skills/create/", create_skills, name="create_skills"),
    path("admin/skills/update/<int:id>/", update_skills, name="update_skills"),
    path("admin/skills/delete/<int:id>/", delete_skills, name="delete_skills"),

    path('download_resume/', download_resume, name='download_resume'),

    #     chat ai qoshilyapti jigar
    # path('chat/', views.chat, name='chat'),

]
