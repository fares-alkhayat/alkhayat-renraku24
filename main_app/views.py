from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from .models import Channel, Subchannel, Topic, Discussion, Message


def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('/dashboard')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'registration/signup.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

def channels(request):
    channels = Channel.objects.all()
    return render(request, 'channels.html',{'channels': channels})

def subchannels(request, id):
    channel = Channel.objects.get(id=id)
    subchannels = Subchannel.objects.filter(channel_id=channel.id)
    return render(request, 'subchannels.html',{'channels': channels, 'subchannels': subchannels})

def topics(request, id):
    subchannel = Subchannel.objects.get(id=id)
    topics = Topic.objects.filter(subchannel_id=subchannel.id)
    return render(request, 'topics.html',{'subchannels': subchannels, 'topics': topics})

def discussions(request, id):
    topic = Topic.objects.get(id=id)
    discussions = Discussion.objects.filter(topic_id=topic.id)
    return render(request, 'discussions.html',{'topics': topics, 'discussions': discussions})

def messages(request, id):
    discussion = Discussion.objects.get(id=id)
    messages = Message.objects.filter(discussion_id=discussion.id)
    return render(request, 'messages.html',{'discussions': discussions, 'messages': messages})