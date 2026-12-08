
from django import forms
from .models import Instrumentos


class InstrumentoForm(forms.ModelForm):

    class Meta:
        model = Instrumentos

        fields = [
            "nome",
            "tipo",
            "descrição",
            "disponivel"
        ]

        labels = {
            "nome": "Nome do instrumento",
            "tipo": "Categoria",
            "descrição": "Descrição",
            "disponivel": "Disponível para empréstimo"
        }

        widgets = {
            "nome": forms.TextInput(attrs={
                "placeholder": "Ex: Violão Tagima"
            }),

            "tipo": forms.Select(),

            "descrição": forms.Textarea(attrs={
                "placeholder": "Descreva o instrumento",
                "rows": 3
            }),

            "disponivel": forms.CheckboxInput()
        }
