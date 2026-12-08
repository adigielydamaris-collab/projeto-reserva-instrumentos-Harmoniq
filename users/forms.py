from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class UsuarioForm(UserCreationForm):

    class Meta:
        model = User

        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "password1",
            "password2",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Tradução dos campos

        self.fields['username'].label = 'Nome de usuário'
        self.fields['username'].help_text = (
            'Obrigatório. Até 150 caracteres. '
            'Letras, números e @/./+/-/_ são permitidos.'
        )

        self.fields['first_name'].label = 'Nome'
        self.fields['first_name'].help_text = ''

        self.fields['last_name'].label = 'Sobrenome'
        self.fields['last_name'].help_text = ''

        self.fields['email'].label = 'E-mail'
        self.fields['email'].help_text = ''

        self.fields['password1'].label = 'Senha'
        self.fields['password1'].help_text = (
            'Sua senha deve possuir pelo menos 8 caracteres '
            'e não pode ser muito comum.'
        )

        self.fields['password2'].label = 'Confirmar senha'
        self.fields['password2'].help_text = (
            'Digite novamente sua senha para confirmação.'
        )

        # Tradução das mensagens de erro

        self.fields['password2'].error_messages['password_mismatch'] = (
            'As senhas informadas não coincidem.'
        )
