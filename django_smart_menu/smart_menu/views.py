from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'smart_menu/index.html', {'menu_name': 'main_menu'})