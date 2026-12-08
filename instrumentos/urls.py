from django.urls import path
from . import views

app_name = 'instrumentos'

urlpatterns = [
    path('', views.instrumentosView, name='lista'),
    path('cadastrar/', views.cadastrarInstrumento, name='cadastrar'),
    path('excluir/<int:id>/', views.excluirInstrumento, name='excluir'),
]