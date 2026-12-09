from django.shortcuts import render, redirect, get_object_or_404
from .forms import ClienteForm
from .models import Cliente


def cadastrar(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)

        if form.is_valid():
            cliente = form.save()
            return redirect('clientes:dados', pk=cliente.pk)
    else:
        form = ClienteForm()

    return render(request, 'clientes/cadastrar.html', {
        'form': form
    })

def dados(request, pk):
    cliente = get_object_or_404(
        Cliente,
        pk=pk,
        ativo=True
    )

    objetos = cliente.objetos.filter(ativo=True).order_by('-id')

    return render(request, 'clientes/dados.html', {
        'cliente': cliente,
        'objetos': objetos
    })

def editar(request, pk):
    cliente = get_object_or_404(
        Cliente,
        pk=pk,
        ativo=True
    )

    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)

        if form.is_valid():
            form.save()
            return redirect('clientes:dados', pk=cliente.pk)
    else:
        form = ClienteForm(instance=cliente)

    return render(request, 'clientes/editar.html', {
        'form': form,
        'cliente': cliente
    })

def excluir(request, pk):
    cliente = get_object_or_404(
        Cliente,
        pk=pk,
        ativo=True
    )

    if request.method == 'POST':
        cliente.ativo = False
        cliente.save(update_fields=['ativo', 'data_atualizacao'])

        return redirect('index')

    return render(request, 'clientes/excluir.html', {
        'cliente': cliente
    })
