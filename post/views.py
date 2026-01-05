from django.shortcuts import render
from django.http import HttpResponse

def home_page(request):
    # запрос в базу данных
    # обработка данных

    name = "Masha"

    return render(request, 'index.html', {
        'name': name
    })


def about_page(request):
    return HttpResponse("Это страница о нас")