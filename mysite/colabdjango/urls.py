from django.urls import path
from .views import (PredictScore, PredictPrice, PredictTelecom, PredictBank, PredictAvocado, PredictTitanic, PredictMushrooms, PredictDiabetes)
from rest_framework import routers

router = routers.SimpleRouter()

urlpatterns = [
    path('score/', PredictScore.as_view(), name='predict_score'),
    path('predict/', PredictPrice.as_view(), name='predict_price'),
    path('telecom/', PredictTelecom.as_view(), name='predict_telecom'),
    path('bank/', PredictBank.as_view(), name='predict_bank'),
    path('avocado/', PredictAvocado.as_view(), name='predict_avocado'),
    path('titanic/', PredictTitanic.as_view(), name='predict_titanic'),
    path('mushrooms/', PredictMushrooms.as_view(), name='predict_mushrooms'),
    path('diabetes/', PredictDiabetes.as_view(), name='predict_diabetes'),
]