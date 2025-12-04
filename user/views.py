from django.http import JsonResponse
from django.shortcuts import render
from django.views import View

from user.models import DjUser


# Create your views here.

class TestView(View):
    def get(self, request):
        user = DjUser.objects.create(username='admin', password='123456')
        return JsonResponse({'code': 200, 'msg': 'ok', 'data': user.id})