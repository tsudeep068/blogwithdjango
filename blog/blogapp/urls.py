from django.urls import path
from . import views
from django.contrib.auth import views as auth_views



urlpatterns = [
    path('', views.dashboard_home, name='dashboard-home'),
    path('base/', views.base, name='base'),
    path('addblog/', views.addblog, name='addblog'),
    path('addcategory/', views.addcategory, name='addcategory'),
    path('manageblog/', views.manageblog, name='manageblog'),
    path('managecategory/', views.managecategory, name='managecategory'),
    path('delete-blog/<int:pk>/', views.deleteblog, name='deleteblog'),
    path('delete-category/<int:pk>/', views.deletecategory, name='deletecategory'),
    path('update-blog/<int:pk>/', views.updateblog, name='updateblog'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('public/', views.public, name='public'),
    path('blog/', views.blog_home, name='blog_home'),
    path('blog/<int:pk>/', views.blog_detail, name='blog_detail'),
    path('bill/', views.bill, name='bill'),


]

