# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

from django import forms
from .models import NamePicture


class Form(forms.ModelForm):
    class Meta:
        model = NamePicture
        fields = ("names",)
