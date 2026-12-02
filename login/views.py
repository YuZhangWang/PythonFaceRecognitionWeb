# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

import hmac

import requests
from camera.views import Camera2
from django.http import HttpResponse
from django.shortcuts import render
from lxml import etree
from register import models

Books = []
DoubanHeaders = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    )
}


# 获取每页地址
def GetUrl():
    Books.clear()
    for Index in range(10):
        Url = "https://book.douban.com/top250?start={}".format(Index * 25)
        UrlData(Url)


# 获取每页数据
def UrlData(Url):
    try:
        Response = requests.get(Url, headers=DoubanHeaders, timeout=15)
        Response.raise_for_status()
        Page = etree.HTML(Response.text)
        BookRows = Page.xpath('//*[@id="content"]/div/div[1]/div/table/tr')
    except (requests.RequestException, AttributeError):
        return

    for BookRow in BookRows:
        try:
            Name = BookRow.xpath("./td[2]/div/a/text()")[0].strip()
            Score = BookRow.xpath("./td[2]/div/span[2]/text()")[0].strip()
            Comment = BookRow.xpath("./td[2]/div/span[3]/text()")[0].replace("(", "").replace(")", "").strip()
            Information = BookRow.xpath("./td[2]/p[1]/text()")[0].strip()
        except (IndexError, AttributeError):
            continue
        Books.append(f"《{Name}》--{Score}分--{Comment}--{Information}")


def Facelogin(request):
    if request.method == "POST":
        Name = Camera2()
        if not Name:
            return HttpResponse("人脸认证失败")
        else:
            GetUrl()
            Context = {
                "name": Name,
                "books": Books,
            }
            return render(request, "login.html", context=Context)
    else:
        return render(request, "camera.html")


def Tologin(request):
    if request.method == "POST":
        Username = request.POST.get("usernameOrEmail", None)
        Password = request.POST.get("password", None)
        # faceValue = camera(username)
        if Username and Password:  # 确保用户名和密码都不为空
            try:
                User = models.Userdata.objects.get(username=Username)
            except models.Userdata.DoesNotExist:
                try:
                    User = models.Userdata.objects.get(email=Username)
                except models.Userdata.DoesNotExist:
                    return render(request, "failed.html")
            if hmac.compare_digest(str(User.password), str(Password)):
                GetUrl()
                Context = {
                    "name": Username,
                    "books": Books,
                }
                return render(request, "login.html", context=Context)
            else:
                return render(request, "failed.html")
        else:
            return render(request, "logout.html")
    else:
        return render(request, "logout.html")


def Login(request):
    return render(request, "login.html")
