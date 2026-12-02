# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

import cv2
import face_recognition


# 创建人脸检测级联分类器对象实例
FaceCascade = cv2.CascadeClassifier("cascades\\haarcascade_frontalface_default.xml")


# 使用ORM
# all()返回的是QuerySet 数据类型；values()返回的是ValuesQuerySet 数据类型
def ChangeToJson(PhotoData):
    Image = face_recognition.load_image_file(PhotoData)
    FaceEncoding = face_recognition.face_encodings(Image)[0]
    StringInformation = FaceEncoding.tostring()
    return StringInformation
