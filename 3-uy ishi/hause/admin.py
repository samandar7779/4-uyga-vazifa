from django.contrib import admin
from .models import ConstructionCompany, Building, Comment

admin.site.register(Comment)
admin.site.register(Building)
admin.site.register(ConstructionCompany)

