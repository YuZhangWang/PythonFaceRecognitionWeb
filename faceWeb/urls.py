# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

"""faceWeb URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from django.conf.urls import url
from faceDataManagement.views import Data, UploadFile, Index, Chouqian
from camera.views import Home
from django.views.static import serve

from login.views import Login, Tologin
from register.views import Register

from login.views import Facelogin

urlpatterns = [
    url(r"^admin/", admin.site.urls),
    url(r"^index/", Index),
    url(r"^data/$", Data),
    url(r"^uploadFile/", UploadFile),
    url(r"^camera/", Facelogin),
    url(r"^$", Home),
    url(r"^facePhoto/(?P<path>.*)$", serve, {"document_root": "facePhoto"}),
    url(r"^chouqian/facePhoto/(?P<path>.*)$", serve, {"document_root": "facePhoto"}),
    url(r"^chouqian/", Chouqian),
    path(r"register/", Register),
    path(r"login/", Login),
    path(r"logout/", Tologin),
]
