from django.urls import path
from . import views

urlpatterns = [
    path("", views.catalogue, name="catalogue"),
    path("borrow/", views.borrow_request, name="borrow_request"),
    path("my-requests/", views.my_requests, name="my_requests"),
    path("records/<int:pk>/", views.record_detail, name="record_detail"),
]
