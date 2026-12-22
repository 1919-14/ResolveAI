from django.contrib import admin
from .models import Policy, Ticket
admin.site.register([Policy, Ticket])
