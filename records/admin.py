from django.contrib import admin
from .models import Deptmnt,Doctors,Booking,Contact

# Register your models here.

class departmentAdmin(admin.ModelAdmin):
    pass
admin.site.register(Deptmnt, departmentAdmin)

class DoctorAdmin(admin.ModelAdmin):
    pass
admin.site.register(Doctors, DoctorAdmin)

class ContactAdmin(admin.ModelAdmin):
    pass
admin.site.register(Contact,ContactAdmin)

class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'p_name', 'p_email', 'p_phone', 'doc_name', 'booking_date', 'booked_on')
admin.site.register(Booking,BookingAdmin)