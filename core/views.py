from django.shortcuts import render
from django.http import JsonResponse
from .analysis import get_analysis

def dashboard(request):
    return render(request, 'index.html')

def analyze_area(request):
    try:
        lat = float(request.GET.get('lat', -3.9667))
        lon = float(request.GET.get('lon', 39.5500))
        mode = request.GET.get('mode', 'vegetation')
        
        # NEW: Get the year from the frontend, default to 2025
        year = int(request.GET.get('year', 2025))
        
        data = get_analysis(lat, lon, mode, year)
        
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)