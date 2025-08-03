from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name='tweetapp'

urlpatterns = [
    path('',views.listtweet,name='listtweet'),
    path('addtweet/',views.addtweet,name='addtweet'),
    path('addtweetbyform',views.addtweetbyform,name='addtweetbyform'),
    path('addtweetbymodelform',views.addtweetbymodelform,name='addtweetbymodelform'),
    path('signup/',views.SignUpViews.as_view(),name='signup'),
     # Login sayfası
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),

    # Logout işlemi
    path('logout/', auth_views.LogoutView.as_view(next_page='tweetapp:login'), name='logout'),
    
    path('deletetweet/<int:id>',views.deletetweet,name='deletetweet'),

] 