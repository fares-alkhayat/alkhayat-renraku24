from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from .models import Channel, Subchannel, Topic, Discussion, Message, CustomUser
from .forms import TopicForm, DiscussionForm, MessageForm, RegistForm, UserEditForm
from django.contrib import messages


def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('/dashboard')

    if request.method == 'POST':
        form = RegistForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/dashboard')
    else:
        form = RegistForm()

    return render(request, 'registration/signup.html', {'form': form})

def edit_user(request, id):
    user = CustomUser.objects.get(id=id)
    if request.user.id == user.id:
        if request.method == 'POST':
            form = UserEditForm(request.POST, instance=user)
            if form.is_valid():
                user = form.save()
            return redirect('/dashboard')
    else:
            messages.add_message(request, messages.ERROR, "This action cannot be done because you are not currently signed in.")

    form = UserEditForm(instance=user)
    return render(request,'edit_user.html',{'form':form})

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

def goto(request):
    return render(request, 'go-to.html')

def channels(request):
    channels = Channel.objects.all().order_by('id').values()
    return render(request, 'channels.html',{'channels': channels})

def subchannels(request, id):
    channel = Channel.objects.get(id=id)
    subchannels = Subchannel.objects.filter(channel_id=channel.id).order_by('id').values()
    return render(request, 'subchannels.html',{'channels': channels, 'subchannels': subchannels})

def all_subchannels(request):
    subchannels = Subchannel.objects.all().order_by('id').values()
    return render(request, 'all_subchannels.html',{'subchannels': subchannels})

def topics(request, id):
    subchannel = Subchannel.objects.get(id=id)
    topics = Topic.objects.filter(subchannel_id=subchannel.id)
    return render(request, 'topics.html',{'subchannels': subchannels, 'topics': topics})

def discussions(request, id):
    topic = Topic.objects.get(id=id)
    discussions = Discussion.objects.filter(topic_id=topic.id)
    return render(request, 'discussions.html',{'topics': topics, 'discussions': discussions})

# def discussions_by_topic_number(request, id):
#   topic = Topic.objects.get(id=id)
#   discussions = Discussion.objects.filter(discussion_number=id)
#   return render(request, 'discussions.html',{'topics': topic, 'discussions': discussions})

def message_list(request, id):
    discussion = Discussion.objects.get(id=id)
    messagelist = Message.objects.filter(discussion_id=discussion.id)
    return render(request, 'messages.html',{'discussions': discussions, 'messages': messagelist})

# def message_list_by_discussion_number(request, id):
#    discussion = Discussion.objects.get(id=id)
#    messagelist = Message.objects.filter(discussion_id=discussion.discussion_number)
#    return render(request, 'messages.html',{'discussions': discussions, 'messages': messagelist})

def create_topic(request):
    if request.method == 'POST':
        form = TopicForm(request.POST)
        if form.is_valid():
            topic = form.save(commit = False)
            topic.created_by = request.user
            topic = form.save()
            return redirect(f'/subchannel/{topic.subchannel_id.id}')

    form = TopicForm()
    return render(request,'topic_form.html',{'form':form})

def create_discussion(request):
    if request.method == 'POST':
        form = DiscussionForm(request.POST)
        if form.is_valid():
            discussion = form.save(commit = False)
            discussion.created_by = request.user
            discussion = form.save()
            return redirect(f'/topic/{discussion.topic_id.id}')

    form = DiscussionForm()
    return render(request,'discussion_form.html',{'form': form})

def create_message(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit = False)
            message.created_by = request.user
            message = form.save()
            return redirect(f'/discussion/{message.discussion_id.id}')

    form = MessageForm()
    return render(request,'message_form.html',{'form':form})

def edit_topic(request, id):
    topic = Topic.objects.get(id=id)
    if request.user.id == topic.created_by.id:
        if request.method == 'POST':
            form = TopicForm(request.POST, instance=topic)
            if form.is_valid():
                topic = form.save()
            return redirect(f'/subchannel/{topic.subchannel_id.id}')
    else:
            messages.add_message(request, messages.ERROR, "This action cannot be done because this topic does not belong to you, or you are not currently signed in.")

    form = TopicForm(instance=topic)
    return render(request,'topic_form.html',{'form':form})

def edit_discussion(request, id):
    discussion = Discussion.objects.get(id=id)
    if request.user.id == discussion.created_by.id:
        if request.method == 'POST':
            form = DiscussionForm(request.POST, instance=discussion)
            if form.is_valid():
                discussion = form.save()
            return redirect(f'/subchannel/{discussion.topic_id.id}')
    else:
        messages.add_message(request, messages.ERROR, "This action cannot be done because this discussion does not belong to you, or you are not currently signed in.")


    form = DiscussionForm(instance=discussion)
    return render(request,'discussion_form.html',{'form':form})

def edit_message(request, id):
    message = Message.objects.get(id=id)
    if request.user.id == message.created_by.id: 
        if request.method == 'POST':
            form = MessageForm(request.POST, instance=message)
            if form.is_valid():
                message = form.save()
                return redirect(f'/subchannel/{message.discussion_id.id}')
    else:
        messages.add_message(request, messages.ERROR, "This action cannot be done because this message does not belong to you, or you are not currently signed in.")

    form = MessageForm(instance=message)
    return render(request,'message_form.html',{'form':form})

def delete_topic(request, id):
    topic = Topic.objects.get(id=id)
    return render(request,'topic_delete_confirm.html',{'topic': topic})

def delete_topic_confirm(request, id):
    topic = Topic.objects.get(id=id)
    if request.user.id == topic.created_by.id: 
        topic.delete()
        return redirect(f'/subchannel/{topic.subchannel_id.id}')
    else:
        messages.add_message(request, messages.ERROR, "This action cannot be done because this topic does not belong to you, or you are not currently signed in.")

def delete_discussion(request, id):
    discussion = Discussion.objects.get(id=id)
    return render(request,'discussion_delete_confirm.html',{'discussion': discussion})

def delete_discussion_confirm(request, id):
    discussion = Discussion.objects.get(id=id)
    if request.user.id == discussion.created_by.id: 
        discussion.delete()
        return redirect(f'/subchannel/{discussion.topic_id.id}')
    else:
        messages.add_message(request, messages.ERROR, "This action cannot be done because this discussion does not belong to you, or you are not currently signed in.")

def delete_message(request, id):
    message = Message.objects.get(id=id)
    return render(request,'message_delete_confirm.html',{'message': message})

def delete_message_confirm(request, id):
    message = Message.objects.get(id=id)
    if request.user.id == message.created_by.id: 
        message.delete()
        return redirect(f'/subchannel/{message.discussion_id.id}')
    else:
        messages.add_message(request, messages.ERROR, "This action cannot be done because this message does not belong to you, or you are not currently signed in.")


def subchannel_search(request):
    number = request.GET['query']
    return redirect(f'/subchannel/{number}')

def topic_search(request):
    number = request.GET['query']
    return redirect(f'/topic/{number}')

def discussion_search(request):
    number = request.GET['query']
    return redirect(f'/discussion/{number}')

def today(request):
    return render(request, 'today.html')

def database(request):
    return render(request, 'database.html')