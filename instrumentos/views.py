
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Instrumentos
from .forms import InstrumentoForm


# Verificar se o usuário é administrador
def administrador(user):
    return user.is_authenticated and user.is_staff

# LISTA DE INSTRUMENTOS
@login_required
def instrumentosView(request):

    # Categorias disponíveis
    categorias = {
        "cordas": "Cordas",
        "sopro": "Sopro",
        "percussao": "Percussão",
        "teclas": "Teclas",
    }

    # Identifica a categoria selecionada
    categoria_atual = request.GET.get("categoria", "")

    # Recupera todos os instrumentos
    lista = Instrumentos.objects.all().order_by("nome")

    # Filtra pela categoria selecionada
    if categoria_atual in categorias:
        lista = lista.filter(
            tipo=categorias[categoria_atual]
        )
    else:
        categoria_atual = ""

    # Pesquisa por nome, tipo ou descrição
    busca = request.GET.get("q", "").strip()

    if busca:
        lista = lista.filter(
            Q(nome__icontains=busca) |
            Q(tipo__icontains=busca) |
            Q(descrição__icontains=busca)
        )

    # Paginação: 6 instrumentos por página
    paginator = Paginator(lista, 6)

    numero_pagina = request.GET.get("page")

    instrumentos = paginator.get_page(numero_pagina)

    # Nome da categoria selecionada
    nome_categoria = (
        categorias.get(categoria_atual, "Todos os instrumentos")
    )

    contexto = {
        "instrumentos": instrumentos,
        "categorias": categorias,
        "categoria_atual": categoria_atual,
        "nome_categoria": nome_categoria,
        "busca": busca,
    }

    return render(
        request,
        "instrumentos/lista.html",
        contexto
    )


# CADASTRAR INSTRUMENTO
@login_required
@user_passes_test(administrador)
def cadastrarInstrumento(request):

    if request.method == "POST":

        form = InstrumentoForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Instrumento cadastrado com sucesso!"
            )

            return redirect("instrumentos:lista")

    else:
        form = InstrumentoForm()

    return render(
        request,
        "instrumentos/cadastrar.html",
        {"form": form}
    )

# EDITAR INSTRUMENTO
@login_required
@user_passes_test(administrador)
def editarInstrumento(request, id):

    instrumento = get_object_or_404(
        Instrumentos,
        id=id
    )

    if request.method == "POST":

        form = InstrumentoForm(
            request.POST,
            instance=instrumento
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Instrumento atualizado com sucesso!"
            )

            return redirect("instrumentos:lista")

    else:
        form = InstrumentoForm(instance=instrumento)

    return render(
        request,
        "instrumentos/editar.html",
        {
            "form": form,
            "instrumento": instrumento
        }
    )

# EXCLUIR INSTRUMENTO
@login_required
@user_passes_test(administrador)
def excluirInstrumento(request, id):

    if request.method == "POST":

        instrumento = get_object_or_404(
            Instrumentos,
            id=id
        )

        nome = instrumento.nome

        instrumento.delete()

        messages.success(
            request,
            f'O instrumento "{nome}" foi removido com sucesso!'
        )

    return redirect("instrumentos:lista")


# HOME ORIGINAL DO PROJETO
def homeView(request):

    instrumentos = Instrumentos.objects.all()

    context = {
        "instrumentos": instrumentos
    }

    return render(
        request,
        "instrumentos/home.html",
        context
    )
