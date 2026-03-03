from django.urls import path
from backend.views import delete_fun, show,add,employee_display,employee_details,update_fun

urlpatterns = [
    path('show',show,name="show"),
    path('add',add,name='insert'),
    path('delete_url/<int:id>',delete_fun,name='delete_url_name'),
    path('employee_display',employee_display,name='employee_url_name'),
    path('employee_index',employee_details,name='employee_index_url'),
    path('update_url/<int:id>',update_fun,name='update_url_name')
]
