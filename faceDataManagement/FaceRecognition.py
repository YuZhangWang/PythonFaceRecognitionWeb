# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

import cv2


# 创建人脸检测级联分类器对象实例
FaceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
