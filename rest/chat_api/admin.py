from django.contrib import admin
from .models import Color , Person ,Employee

class ColorAdmin(admin.ModelAdmin):
    list_display = ['id','color_name']

class PersonAdmin(admin.ModelAdmin):
    list_display = ['id','color','name','age']


#.....With Out Rest..........


class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['id','name','age','city']



admin.site.register(Color,ColorAdmin)
admin.site.register(Person,PersonAdmin)
admin.site.register(Employee,EmployeeAdmin)