from django.contrib import admin
from .models import mym_Answer, mym_Question

admin.site.register(mym_Question)
admin.site.register(mym_Answer)
