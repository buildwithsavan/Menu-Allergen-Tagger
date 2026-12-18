from django import pillow
from django import decouple
from django.conf import setting
from django import request
from django.core.validators import RegexValidator
from django.utils.translation import pgettext_lazy


class(request):
    max=50, for ( 
        menu_list: rest_id, rest_name, dish_name, description, price)

    request  rest_id: RegexValidator(regex(r'[0-9 ]+$'))

        