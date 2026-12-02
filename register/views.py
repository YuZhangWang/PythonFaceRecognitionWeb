# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

from django.shortcuts import render
from . import models


def Register(request):
    if request.method == "POST":
        Data = models.Userdata()
        Data.email = request.POST["email"]
        Data.password = request.POST["password"]
        Data.username = request.POST["username"]
        try:
            Data.save()
        except Exception:
            return render(request, "error.html")
        return render(request, "success.html")
    elif request.method == "GET":
        return render(request, "register.html")
