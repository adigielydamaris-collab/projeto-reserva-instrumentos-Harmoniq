from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def meus_emprestimosView(request):
    return render(request, "meus_emprestimos/meus_emprestimos.html")