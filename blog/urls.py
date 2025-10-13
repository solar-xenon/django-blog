from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='index'),  # Homepage
    path('post/<int:pk>/', views.post_detail, name='post_detail'),  # View individual post
    path('post/new/', views.post_new, name='post_new'),  # Create new post
    path('post/<int:pk>/comment/', views.add_comment_to_post, name='add_comment_to_post'),  # Add comment
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),  # Login page
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),  # Logout
]
