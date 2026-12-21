from django.shortcuts import render


def miniapp_page(request):
    return render(request, template_name='index.html')