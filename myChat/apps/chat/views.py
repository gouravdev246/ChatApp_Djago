from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Chat
from django.db.models import Q
from django.utils.dateformat import DateFormat
from django.http import JsonResponse
# Create your views here.

@login_required
def Chatroom(request , username):
    r = User.objects.filter(username=username).first()
    chat = Chat.objects.filter(
        (Q( sender= request.user) & Q(receiver = r)) |
        (Q( sender= r) & Q(receiver = request.user)) 

    ).order_by("timestamp")

    if request.method == "POST":
        msg = request.POST.get('msg')
        if msg:
            Chat.objects.create(
                sender = request.user ,
                receiver = r ,
                message = msg
            )
    return render(request , 'chat/chatroom.html' , {'r':r , 'messages':chat})


@login_required
def get_messgae(request , username):
    r = User.objects.filter(username=username).first()
    chat = Chat.objects.filter(
        (Q( sender= request.user) & Q(receiver = r)) |
        (Q( sender= r) & Q(receiver = request.user)) 

    ).order_by("timestamp")

    message_date = [
        {
        "sender" : message.sender.username , 
        "message" : message.message ,
        "timestamp" : DateFormat(message.timestamp).format("H:i")
    }
    for message in chat
    
    ]
    return JsonResponse({"messages":message_date})