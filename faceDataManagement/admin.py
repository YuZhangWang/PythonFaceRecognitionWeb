# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

from django.contrib import admin
from .models import NamePicture


class FaceAdmin(admin.ModelAdmin):
    list_display = (
        "picture",
        "names",
    )

    fieldsets = ((None, {"fields": ("names", "picture")}),)

    list_editable = ["names"]


admin.site.register(NamePicture, FaceAdmin)
