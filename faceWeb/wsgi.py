# @author: YuZhangWang
# @date: 2022-02-13 17:34:04
# @link: https://yuzhang.wang/

"""
WSGI config for faceWeb project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/3.0/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "faceWeb.settings")

application = get_wsgi_application()
