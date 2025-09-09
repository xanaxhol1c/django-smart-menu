from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'smart_menu/index.html', {'menu_name': 'main_menu', 'title' : 'Головна'})

def about_us(request):
    return render(request, 'smart_menu/index.html', {'menu_name': 'main_menu', 'title' : 'Про нас'})

def founding(request):
    return render(request, 'smart_menu/index.html', {'menu_name': 'main_menu', 'title' : 'Заснування'})

def contacts(request):
    return render(request, 'smart_menu/index.html', {'menu_name': 'main_menu', 'title' : 'Контакти'})