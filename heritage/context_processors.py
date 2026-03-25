# heritage/context_processors.py
from .models import PalaceInfo

def palace_info(request):
    return {
        'palace_info': PalaceInfo.objects.first()
    }