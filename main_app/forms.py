from .models import Topic, Discussion, Message, CustomUser
from django import forms
from django.contrib.auth.forms import UserCreationForm



class TopicForm(forms.ModelForm):
    class Meta:
        model=Topic
        fields=['topic_name','topic_description','topic_rules','subchannel_id']

class DiscussionForm(forms.ModelForm):
    class Meta:
        model=Discussion
        fields=['discussion_name','discussion_message','topic_id']

class MessageForm(forms.ModelForm):
    class Meta:
        model=Message
        fields=['message_text','discussion_id']

class RegistForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('about','gender','date_of_birth','country','language','timezone')

class UserEditForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('first_name','last_name','about','gender','date_of_birth','country','language','timezone')