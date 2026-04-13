from django.urls import path
from . import views

urlpatterns=[
    path('home/', views.home , name="home"),
    path('addtask/',views.add_task, name="add_task"),
    path('updatetask/<int:id>',views.update_task, name="update_task"),
    path('task/delete/<int:id>/', views.delete_task, name='delete_task'),
    path('togglestatus/<int:id>', views.toggle_status , name="toggle_status")
    
]