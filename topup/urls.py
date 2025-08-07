from django.urls import path
from topup.views import TopUpOrderCreateView,DashboardView

urlpatterns = [
    path('api/topup/', TopUpOrderCreateView.as_view(), name='create-topup'),
]


urlpatterns += [
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
]
