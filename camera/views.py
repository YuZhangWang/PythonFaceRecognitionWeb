# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

import cv2
import pyttsx3
import face_recognition
import numpy as np
import redis
from django.shortcuts import render


def Home(request):
    return render(request, "home.html")


def Camera2():
    FaceCascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    Red = redis.StrictRedis(host="localhost", port=6379, db=1)

    Camera = cv2.VideoCapture(0)
    while True:
        # 参数ret 为True 或者False,代表有没有读取到图片
        # 第二个参数frame表示截取到一帧的图片
        Ret, Frame = Camera.read()
        Gray = cv2.cvtColor(Frame, cv2.COLOR_BGR2GRAY)
        Face = FaceCascade.detectMultiScale(Gray, 1.5, 3)
        for XValue, YValue, Width, Height in Face:
            # 绘制矩形框，颜色值的顺序为BGR，即矩形的颜色为蓝色
            Image = cv2.rectangle(Frame, (XValue, YValue), (XValue + Width, YValue + Height), (0, 0, 255), 2)
            Gray[YValue : YValue + Height, XValue : XValue + Width]
            Frame[YValue : YValue + Height, XValue : XValue + Width]
            # 在检测到的人脸区域内检测眼睛
            # eyes = eye_cascade.detectMultiScale(roi_gray)
            # for (ex, ey, ew, eh) in eyes:
            # cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)
        cv2.imshow("camera", Frame)

        DeepIndex = cv2.waitKey(1)
        if DeepIndex == ord("s"):
            RgbFrame = Frame[:, :, ::-1]

            # 获取画面中的所有人脸位置及人脸特征码

            FaceLocations = face_recognition.face_locations(RgbFrame)
            FaceEncodings = face_recognition.face_encodings(RgbFrame, FaceLocations)

            # 对获取的每个人脸进行识别比对
            Flag = False
            for (_Top, _Right, _Bottom, _Left), FaceEncoding in list(zip(FaceLocations, FaceEncodings)):
                print(FaceEncoding)
                print(FaceEncoding.shape)

                # 对其中一个人脸的比对结果（可能比对中人脸库中多个人脸）
                # keys = red.keys()
                # for key in keys:
                #     image = face_recognition.load_image_file(red.get(key))
                #     face_encoding = face_recognition.face_encodings(image)[0]
                #     namelist = []
                #     namelist.append(key)
                Faces = Red.keys()
                for Face in Faces:
                    Image = face_recognition.load_image_file(Red.get(Face))
                    FaceEncodings = face_recognition.face_encodings(Image)[0]
                    print(np.array(FaceEncodings).shape)
                    print([np.array(FaceEncodings)])
                    Matches = face_recognition.compare_faces(
                        [np.array(list(FaceEncodings))], FaceEncoding, tolerance=0.40
                    )
                    print(Matches)
                    if True in Matches:
                        Engine = pyttsx3.init()
                        Engine.say("你好,{}".format(Face.decode("utf-8")))
                        Camera.release()
                        Flag = True
                        break
            if Flag is False:
                Engine = pyttsx3.init()
                Engine.say("无法识别")
                Camera.release()
                return False
            else:
                Camera.release()
                return Face.decode("utf-8")
        if DeepIndex == ord("q"):
            break


def Camera(Name):
    FaceCascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    Red = redis.StrictRedis(host="localhost", port=6379, db=1)

    CameraValue = cv2.VideoCapture(0)
    while True:
        # 参数ret 为True 或者False,代表有没有读取到图片
        # 第二个参数frame表示截取到一帧的图片
        Ret, Frame = CameraValue.read()
        Gray = cv2.cvtColor(Frame, cv2.COLOR_BGR2GRAY)
        Face = FaceCascade.detectMultiScale(Gray, 1.5, 3)
        for XValue, YValue, Width, Height in Face:
            # 绘制矩形框，颜色值的顺序为BGR，即矩形的颜色为蓝色
            Image = cv2.rectangle(Frame, (XValue, YValue), (XValue + Width, YValue + Height), (0, 0, 255), 2)
            Gray[YValue : YValue + Height, XValue : XValue + Width]
            Frame[YValue : YValue + Height, XValue : XValue + Width]
            # 在检测到的人脸区域内检测眼睛
            # eyes = eye_cascade.detectMultiScale(roi_gray)
            # for (ex, ey, ew, eh) in eyes:
            # cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)
        cv2.imshow("camera", Frame)

        DeepIndex = cv2.waitKey(1)
        if DeepIndex == ord("s"):
            RgbFrame = Frame[:, :, ::-1]

            # 获取画面中的所有人脸位置及人脸特征码

            FaceLocations = face_recognition.face_locations(RgbFrame)
            FaceEncodings = face_recognition.face_encodings(RgbFrame, FaceLocations)

            # 对获取的每个人脸进行识别比对
            Flag = False
            for (_Top, _Right, _Bottom, _Left), FaceEncoding in list(zip(FaceLocations, FaceEncodings)):
                print(FaceEncoding)
                print(FaceEncoding.shape)

                # 对其中一个人脸的比对结果（可能比对中人脸库中多个人脸）
                # keys = red.keys()
                # for key in keys:
                #     image = face_recognition.load_image_file(red.get(key))
                #     face_encoding = face_recognition.face_encodings(image)[0]
                #     namelist = []
                #     namelist.append(key)
                Faces = Red.keys()
                for Face in Faces:
                    Image = face_recognition.load_image_file(Red.get(Face))
                    FaceEncodings = face_recognition.face_encodings(Image)[0]
                    print(np.array(FaceEncodings).shape)
                    print([np.array(FaceEncodings)])
                    Matches = face_recognition.compare_faces(
                        [np.array(list(FaceEncodings))], FaceEncoding, tolerance=0.40
                    )
                    print(Matches)
                    if True in Matches:
                        Engine = pyttsx3.init()
                        Engine.say("你好,{}".format(Face.decode("utf-8")))
                        Engine.runAndWait()
                        Flag = True
                        break
            if Flag is False:
                Engine = pyttsx3.init()
                Engine.say("无法识别")
                Engine.runAndWait()
                CameraValue.release()
                return False
            elif Name == Face.decode("utf-8"):
                CameraValue.release()
                return True
            else:
                CameraValue.release()
                return False
        if DeepIndex == ord("q"):
            break


# keys = red.keys()
# for key in keys:
#     image = face_recognition.load_image_file(red.get(key))
#     face_encoding = face_recognition.face_encodings(image)[0]
#     namelist = []
#     namelist.append(key)
