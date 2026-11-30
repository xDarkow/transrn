from django.shortcuts import render, redirect, get_object_or_404
from .forms import ObjetoForm
from .models import Objeto


def index(request):

    if request.method == 'POST':
        form = ObjetoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('index')

    else:
        form = ObjetoForm()

    objetos = Objeto.objects.all().order_by('-id')

    return render(request, 'objetos/index.html', {
        'form': form,
        'objetos': objetos
    })

def editar(request, pk):

    objeto = get_object_or_404(Objeto, pk=pk)

    if request.method == 'POST':
        form = ObjetoForm(request.POST, instance=objeto)

        if form.is_valid():
            form.save()
            return redirect('index')

    else:
        form = ObjetoForm(instance=objeto)

    return render(request, 'objetos/editar.html', {
        'form': form,
        'objeto': objeto
    })

def excluir(request, pk):

    objeto = get_object_or_404(Objeto, pk=pk)

    if request.method == 'POST':
        objeto.delete()
        return redirect('index')

    return render(request, 'objetos/excluir.html', {
        'objeto': objeto
    })
