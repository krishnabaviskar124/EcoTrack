from django.shortcuts import render


def home(request):
    return render(request, 'dashboard/home.html')


def advisor(request):
    return render(request, 'dashboard/advisor.html')

