from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import UsuarioForm

def cadastrar_usuario(request):
    if request.method == "POST":
        form = UsuarioForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Conta criada com sucesso!")
            return redirect("login")
        else:
            print(form.errors)

    else:
        form = UsuarioForm()

    return render(request, "users/cadastro.html", {"form": form})