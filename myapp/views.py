
from django.shortcuts import render
from .models import Rashifal
from ai_model.predict import generate_rashifal
from datetime import date
# Create your views here.

def home(request):
    rashi = request.GET.get('rashi')
    period = request.GET.get('period', 'daily')

    if rashi:
        today = date.today()
        # Try fetching from DB
        rashifal = Rashifal.objects.filter(rashi=rashi, period=period, date=today).first()
        if not rashifal:
            # Generate using AI
            text = generate_rashifal(rashi, period)
            rashifal = Rashifal.objects.create(rashi=rashi, period=period, date=today, prediction=text)

        return render(request, 'main/index.html', {'rashifal': rashifal})

    return render(request, 'main/index.html')
