from django.urls import path
from .views import CompanyApiView, CompanyDetailApiView, BuildingApiView, BuildingDetailApiView

urlpatterns = [
    path('companies', CompanyApiView.as_view()),
    path('companies/<int:pk>/', CompanyDetailApiView.as_view()),

    path('buildings/<int:pk>/', BuildingDetailApiView.as_view()),
    path('buildings/company/<int:company_id>/', BuildingApiView.as_view()),
    path('buildings/', BuildingApiView.as_view()),

]
