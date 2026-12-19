from .models import Topic, Discussion, Message, CustomUser
from django import forms

class RegistForm(forms.ModelForm):
    class Meta:
        model=CustomUser
        fields=['username','first_name','last_name','email','about','gender','date_of_birth','country','language','timezone']
        
class TopicForm(forms.ModelForm):
    class Meta:
        model=Topic
        fields=['topic_name','topic_description','subchannel_id']

class DiscussionForm(forms.ModelForm):
    class Meta:
        model=Discussion
        fields=['discussion_name','discussion_message','topic_id']

class MessageForm(forms.ModelForm):
    class Meta:
        model=Message
        fields=['message_text','discussion_id']