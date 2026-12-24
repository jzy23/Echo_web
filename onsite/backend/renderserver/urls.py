from django.urls import path
from . import views

urlpatterns = [ 
    path("health", views.health_check, name="health_check"), 
    path("capabilities", views.get_capabilities, name="capabilities"), 
    path("jobs/create", views.create_job, name="job_create"), 
    path("jobs/<str:job_id>/upload", views.upload_job, name="job_upload"), 
    path("jobs/<str:job_id>/start", views.start_job, name="job_start"), 
    path("jobs/<str:job_id>/status", views.get_status, name="job_status"), 
    path("jobs/<str:job_id>/cancel", views.cancel_job, name="job_cancel"), 
    path("jobs/<str:job_id>/download", views.download_result, name="job_download"), 
]