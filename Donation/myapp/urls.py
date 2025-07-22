from django.urls import path
from .views import PatDorAPI, PatDorLoginAPI, DonationAPI
from .views import current_user
urlpatterns = [
    # PatDor endpoints
    path('patdor/', PatDorAPI.as_view()),                 # GET list, POST create (registration)
    path('patdor/<int:patdor_id>/', PatDorAPI.as_view()), # GET, PUT, DELETE single

    # PatDor login endpoint
    path('patdor/login/', PatDorLoginAPI.as_view()),      # POST login

    # Donation endpoints
    path('donation/', DonationAPI.as_view()),             # GET list, POST create
    path('donation/<int:donation_id>/', DonationAPI.as_view()),  # GET, PUT, DELETE single

    path('current_user/', current_user),
]
