# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

from django.db import models


class NamePicture(models.Model):
    names = models.CharField(max_length=128, verbose_name="姓名")
    picture = models.CharField(max_length=128, verbose_name="picture")

    def __str__(self):
        return "<names: {}>".format(self.names)

    @classmethod
    def GetAll(cls):
        return cls.objects.all()

    def GetName(self):
        return self.names
