from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.models import User
from django import forms
from .models import Message

# Simple register form
class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username', 'password']

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            login(request, user)
            return redirect('chat')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

@login_required
def chat_view(request):
    if request.method == 'POST':
        text = request.POST.get('text')
        if text.strip():
            Message.objects.create(sender=request.user, text=text)
            return redirect('chat')
    messages = Message.objects.all()
    return render(request, 'chat.html', {'messages': messages})
