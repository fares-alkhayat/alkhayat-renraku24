from django.contrib import admin
from .models import Channel, Subchannel, Topic, Discussion, Message

admin.site.register(Channel)
admin.site.register(Subchannel)
admin.site.register(Topic)
admin.site.register(Discussion)
admin.site.register(Message)