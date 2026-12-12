from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from .models import Thought


def home(request):
    thought = Thought.objects.order_by('-created_at').first()

    return render(request, 'core/home.html', {
        'thought': thought
    })

