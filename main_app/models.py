from django.db import models
from django_countries.fields import CountryField
from zoneinfo import ZoneInfo
import pytz
from timezone_field import TimeZoneField
from django.core.exceptions import ValidationError
from unixtimestampfield.fields import UnixTimeStampField

# Create your models here.
from django.contrib.auth.models import AbstractUser
import uuid
from datetime import date

languages = [
    ('ja', 'Japanese'),
    ('en', 'English'),
    ('fr', 'French'),
    ('es', 'Spanish; Castilian'),
    ('de', 'German'),
    ('it', 'Italian'),
    ('nl', 'Dutch; Flemish'),
    ('pt', 'Portuguese'),
    ('sv', 'Swedish'),
    ('nn', 'Norwegian Nynorsk; Nynorsk, Norwegian'),
    ('nb', 'Bokmål, Norwegian; Norwegian Bokmål'),
    ('no', 'Norwegian'),
    ('da', 'Danish'),
    ('fo', 'Faroese'),
    ('fi', 'Finnish'),
    ('et', 'Estonian'),
    ('is', 'Icelandic'),
    ('el', 'Greek, Modern (1453-)'),
    ('cs', 'Czech'),
    ('hu', 'Hungarian'),
    ('lv', 'Latvian'),
    ('lt', 'Lithuanian'),
    ('mt', 'Maltese'),
    ('pl', 'Polish'),
    ('sk', 'Slovak'),
    ('sl', 'Slovenian'),
    ('bg', 'Bulgarian'),
    ('ga', 'Irish'),
    ('ro', 'Romanian; Moldavian; Moldovan'),
    ('hr', 'Croatian'),
    ('gd', 'Gaelic; Scottish Gaelic'),
    ('cy', 'Welsh'),
    ('ar', 'Arabic'),
    ('ko', 'Korean'),
    ('zh', 'Chinese'),
    ('yue', 'Cantonese'),
    ('id', 'Indonesian'),
    ('ms', 'Malay'),
    ('vi', 'Vietnamese'),
    ('th', 'Thai'),
]

gender = [
    ('Male', 'Male'), ('Female', 'Female')
]

# Create your models here.
class CustomUser(AbstractUser):
     id = models.BigAutoField(primary_key=True, null=False)
     user_uuid = models.UUIDField(default=uuid.uuid7, null=False, editable=False)
     about = models.TextField()
     gender = models.CharField(choices=gender, null=False, default='M')
     country = CountryField()
     date_of_birth = models.DateField(default=date.today)
     language = models.CharField(choices=languages, default='en')
     timezone = TimeZoneField(choices_display="WITH_GMT_OFFSET", use_pytz=True)
     class Roles(models.TextChoices):
         ADMIN = "Admin", "Admin"
         MODERATOR = "Moderator", "Moderator"
         USER = "User", "User"

#     role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.USER)

import uuid
from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

# Create your models here.

class Channel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_timestamp = UnixTimeStampField(auto_now_add=True, use_numeric=True)
    updated_timestamp = UnixTimeStampField(auto_now=True, use_numeric=True)
    channel_uuid = models.UUIDField(primary_key=False, default=uuid.uuid7, editable=False)
    channel_name = models.CharField(null=False)
    channel_description = models.TextField(null=False)
    created_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True)

    def __str__(self) -> None:
        return f'Channel {self.id}: {self.channel_name}'
    
class Subchannel(models.Model):
    id = models.BigAutoField(primary_key=True, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_timestamp = UnixTimeStampField(auto_now_add=True, use_numeric=True)
    updated_timestamp = UnixTimeStampField(auto_now=True, use_numeric=True)
    subchannel_uuid = models.UUIDField(primary_key=False, default=uuid.uuid7, editable=False)
    subchannel_name = models.CharField(null=False)
    subchannel_description = models.TextField(null=False)
    subchannel_rules = models.TextField()
    created_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True)
    channel_id = models.ForeignKey(Channel, on_delete=models.SET_NULL, related_name='subchannel_contents', null=True)

    def __str__(self) -> None:
        return f'{self.channel_id.id}.{self.id}: {self.channel_id.channel_name} / {self.subchannel_name}'
    
class Topic(models.Model):
    id = models.BigAutoField(primary_key=True, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_timestamp = UnixTimeStampField(auto_now_add=True, use_numeric=True)
    updated_timestamp = UnixTimeStampField(auto_now=True, use_numeric=True)
    topic_uuid = models.UUIDField(primary_key=False, default=uuid.uuid7, editable=False)
    topic_name = models.CharField(null=False)
    topic_description = models.TextField(null=False)
    topic_rules = models.TextField()
    subchannel_id = models.ForeignKey(Subchannel, on_delete=models.SET_NULL, related_name='topic_contents', null=True)
    created_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True)

    def __str__(self) -> None:
        return f'{self.topic_name}'
    
class Discussion(models.Model):
    id = models.BigAutoField(primary_key=True, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_timestamp = UnixTimeStampField(auto_now_add=True)
    created_timestamp = UnixTimeStampField(auto_now_add=True, use_numeric=True)
    updated_timestamp = UnixTimeStampField(auto_now=True, use_numeric=True)
    discussion_uuid = models.UUIDField(primary_key=False, default=uuid.uuid7, editable=False)
    discussion_name = models.CharField(null=False, default='')    
    discussion_message = models.TextField(null=False)
    discussion_rules = models.TextField()
    topic_id = models.ForeignKey(Topic, on_delete=models.SET_NULL, related_name='discussion_contents', null=True)
    # upvote_count =
    # downvote_count =
    created_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True)

    def __str__(self) -> None:
        return f'{self.discussion_name}'
    
class Message(models.Model):
    id = models.BigAutoField(primary_key=True, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_timestamp = UnixTimeStampField(auto_now_add=True, use_numeric=True)
    updated_timestamp = UnixTimeStampField(auto_now=True, use_numeric=True)
    message_uuid = models.UUIDField(primary_key=False, default=uuid.uuid7, editable=False)
    message_text = models.TextField(null=False)
    discussion_id = models.ForeignKey(Discussion, on_delete=models.SET_NULL, related_name='message_of_discussion', null=True)
    # upvote_count =
    # downvote_count =
    created_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True)

    def __str__(self) -> None:
        return f'{self.message_text}'

class Meta:
    db_table='channels'
    db_table='subchannels'
    db_table='topics'
    db_table='discussions'
    db_table='messages'