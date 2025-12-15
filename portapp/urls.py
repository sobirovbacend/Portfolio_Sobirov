from .views import *
from django.urls import path

urlpatterns = [
    path('', index, name='index'),
    path('about/', about_page, name='about'),
    path('portfolio/', portfolio, name='portfolio'),
    path('contact/', contact, name='contact'),
    path('portfolio/<int:pk>/', portfolio, name='portfolio'),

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

    path('admin/portfolio/category/', portfolio_admin_page, name='portfolio_admin_page'),
    # CRUD amallari
    path('admin/portfolio/add/', portfolio_category_add, name='portfolio_category_add'),
    path('portfolio/update/<int:pk>/', portfolio_category_update, name='portfolio_category_update'),
    path('admin/portfolio/delete/<int:pk>/', portfolio_category_delete, name='portfolio_category_delete'),

    # Item CRUD
    path('portfolio/item/add/', portfoliopage_add, name='portfoliopage_add'),
    path('portfolio/item/<int:pk>/edit/', portfoliopage_update, name='portfoliopage_update'),
    path('portfolio/item/<int:pk>/delete/', portfoliopage_delete, name='portfoliopage_delete'),
    path("contact/", contact, name="contact"),

    path("admin/services/create/", create_services, name="create_services"),
    path("admin/timelines/create/", create_timelines, name="create_timelines"),

    path('admin/contact/', update_contact_page, name='update_contact_page'),

    # path('portfolio/start_page',portfolioPageStart, name='portfolioPageStart'),
    path('download_resume/', download_resume, name='download_resume'),

]
