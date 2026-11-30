from django.shortcuts import render
from django.db import models
from .models import Produto


def estoque(request):
    produtos = Produto.objects.all()

    busca = request.GET.get('busca', '')
    if busca:
        produtos = produtos.filter(nome__icontains=busca)

    return render(request, 'estoque.html', {
        'produtos': produtos,
        'total': Produto.objects.count(),
        'baixo': Produto.objects.filter(
            quantidade__lte=models.F('estoque_minimo')
        ).count(),
        'busca': busca,
        'usuario': request.user
    })