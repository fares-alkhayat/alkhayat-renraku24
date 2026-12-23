# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup),
    path('dashboard/', views.dashboard),
    path('channel/', views.channels),
    path('channel/<int:id>/', views.subchannels),
    path('subchannel/', views.all_subchannels),
    path('subchannel/<int:id>/', views.topics),
    path('topic/<int:id>/', views.discussions),
    # path('topic/number/<int:id>/', views.discussions_by_topic_number),
    path('discussion/<int:id>/', views.message_list),
    # path('discussion/number/<int:id>/', views.message_list_by_discussion_number),
    path('topic/create/', views.create_topic),
    path('topic/<int:id>/edit/', views.edit_topic),
    path('topic/<int:id>/delete/', views.delete_topic),
    path('topic/<int:id>/delete/yes', views.delete_topic_confirm),
    path('discussion/create/', views.create_discussion),
    path('discussion/<int:id>/edit/', views.edit_discussion),
    path('discussion/<int:id>/delete/', views.delete_discussion),
    path('discussion/<int:id>/delete/yes', views.delete_discussion_confirm),
    path('message/create/', views.create_message),
    path('message/<int:id>/edit/', views.edit_message),
    path('message/<int:id>/delete/', views.delete_message),
    path('message/<int:id>/delete/yes', views.delete_message_confirm),
    path('goto/', views.goto),
    path('search=subchannel/', views.subchannel_search),
    path('search=topic/', views.topic_search),
    path('search=discussion/', views.discussion_search),
    path('today/', views.today),
    path('database/', views.database),
    path('edit-user/<int:id>', views.edit_user)

]
