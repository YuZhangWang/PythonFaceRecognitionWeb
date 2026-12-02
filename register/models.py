# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

from django.db import models


class Userdata(models.Model):
    username = models.CharField(max_length=128, verbose_name="用户名", unique=True)
    password = models.CharField(max_length=256, verbose_name="密码")
    email = models.EmailField(verbose_name="邮箱", unique=True)
    ip = models.CharField(max_length=128, verbose_name="IP地址")
