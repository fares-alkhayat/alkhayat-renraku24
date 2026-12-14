from django.contrib import admin
from .models import Channel, Subchannel, Topic, Discussion, Message, CustomUser
from django.contrib.auth import get_user_model


admin.site.register(Channel)
admin.site.register(Subchannel)
admin.site.register(Topic)
admin.site.register(Discussion)
admin.site.register(Message)

admin.site.register(get_user_model())