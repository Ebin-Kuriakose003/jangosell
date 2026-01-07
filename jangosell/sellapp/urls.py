from django.urls import path
from .views import (
    IndexView,
   login_view,
   user_registration,
   company_registration
)

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('login/', login_view.as_view(), name='login'),
    path('user-register/', user_registration.as_view(), name='user_register'),
   path('company-register/', company_registration.as_view(), name='company_register'),
]
