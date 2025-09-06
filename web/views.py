from django.shortcuts import render

# Vista para la página principal
def index(request):
    return render(request, 'web/index.html')

# Vista para la página de registrar
def registrar(request):
    return render(request, 'web/registrar.html')
