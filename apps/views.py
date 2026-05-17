import requests
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.conf import settings
from .models import AppItem, UserAppSession

@login_required
def home_view(request):
    apps = AppItem.objects.filter(is_active=True).order_by('order', 'name')
    context = {
        'apps': apps,
    }
    return render(request, 'home.html', context)

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'auth/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'auth/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def app_view(request, slug):
    app_item = get_object_or_404(AppItem, slug=slug, is_active=True)
    all_apps = AppItem.objects.filter(is_active=True).order_by('order', 'name')
    
    # Записываем посещение
    UserAppSession.objects.update_or_create(
        user=request.user,
        app=app_item,
    )
    
    context = {
        'app': app_item,
        'all_apps': all_apps,
    }
    return render(request, 'app_viewer.html', context)

@login_required
def api_apps_view(request):
    apps = AppItem.objects.filter(is_active=True).order_by('order', 'name')
    data = [
        {
            'name': app.name,
            'slug': app.slug,
            'aliases': app.aliases,
            'embed_url': app.embed_url,
            'external_url': app.external_url,
            'icon_url': app.icon.url if app.icon else '',
            'category': app.category,
        }
        for app in apps
    ]
    return JsonResponse(data, safe=False)

@login_required
@require_POST
def api_app_visited(request, slug):
    app_item = get_object_or_404(AppItem, slug=slug, is_active=True)
    UserAppSession.objects.update_or_create(
        user=request.user,
        app=app_item,
    )
    return JsonResponse({'status': 'ok'})

@login_required
def weather_data_view(request):
    city = request.GET.get('city', '')
    if not city:
        return JsonResponse({'error': 'Город не указан'}, status=400)
    
    api_key = settings.OPENWEATHER_API_KEY
    if not api_key:
        return JsonResponse({'error': 'Ключ API не настроен'}, status=500)
        
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=ru"
    try:
        response = requests.get(url)
        data = response.json()
        
        if response.status_code == 200:
            return JsonResponse({
                'temp': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'description': data['weather'][0]['description'],
                'icon': data['weather'][0]['icon'],
                'humidity': data['main']['humidity'],
                'wind_speed': data['wind']['speed'],
                'city': data['name']
            })
        else:
            return JsonResponse({'error': data.get('message', 'Ошибка при получении данных')}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
