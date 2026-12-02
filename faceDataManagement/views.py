# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

import random
from pathlib import Path

import redis
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render

from .models import NamePicture

Red = redis.Redis(host="localhost", port=6379, db=1)
PhotoDirectory = Path("facePhoto")


def Data(request):
    Datas = NamePicture.GetAll()

    Context = {
        "datas": Datas,
    }
    return render(request, "data.html", context=Context)


def Index(request):
    return render(request, "index.html")


def UploadFile(request):
    if request.method == "POST":  # 请求方法为POST时，进行处理
        MyFile = request.FILES.get("myfile", None)  # 获取上传的文件，如果没有文件，则默认为None
        if not MyFile:
            return HttpResponse("no files for upload!")

        SafeFileName = Path(MyFile.name).name
        PhotoDirectory.mkdir(parents=True, exist_ok=True)
        PicturePath = PhotoDirectory / SafeFileName
        with PicturePath.open("wb") as Destination:
            for Chunk in MyFile.chunks():
                Destination.write(Chunk)

        PictureLocation = str(PicturePath)
        DataValue = NamePicture()
        DataValue.picture = PictureLocation
        Username = request.POST["username"]
        DataValue.names = Username
        DataValue.save()

        Red.set(Username, PictureLocation)

        return HttpResponseRedirect("/index/")

    elif request.method == "GET":
        return render(request, "index.html")


def Function(FacesName):
    UniqueFaces = list(set(FacesName))
    if len(UniqueFaces) < 3:
        raise ValueError("参与抽签的人脸数量不足 3 个")

    SelectedFaces = random.sample(UniqueFaces, 3)
    Result = {}
    for Face in SelectedFaces:
        FaceText = Face.decode("utf-8") if isinstance(Face, bytes) else str(Face)
        FaceRoute = Red.get(Face)
        if FaceRoute is not None:
            Result[FaceText] = FaceRoute.decode("utf-8")
    return Result


def Chouqian(request):
    RedisClient = redis.StrictRedis(host="localhost", port=6379, db=1)
    FacesName = list(RedisClient.keys())
    DrawResults = [Function(FacesName) for _ in range(9)]

    Courses = [
        "声速测量",
        "粘度系数测定",
        "单缝衍射实验",
        "霍尔效应",
        "电子示波器实验",
        "测薄透镜焦距",
        "迈克尔逊干涉实验",
        "牛顿环和劈尖干涉",
        "分光计测折射率",
        "磁滞回线的测定",
    ]

    Context = {
        "course": Courses,
        "result": DrawResults[0],
        "result1": DrawResults[0],
        "result2": DrawResults[1],
        "result3": DrawResults[2],
        "result4": DrawResults[3],
        "result5": DrawResults[4],
        "result6": DrawResults[5],
        "result7": DrawResults[6],
        "result8": DrawResults[7],
        "result9": DrawResults[8],
    }
    return render(request, "chouqian.html", context=Context)
