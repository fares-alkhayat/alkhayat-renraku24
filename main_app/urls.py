# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup),
    path('dashboard/', views.dashboard),
    path('channel/', views.channels),
    path('channel/<int:id>/', views.subchannels),
    path('subchannel/<int:id>/', views.topics),
    path('topic/<uuid:id>/', views.discussions),
    path('discussion/<uuid:id>/', views.messages)

]
