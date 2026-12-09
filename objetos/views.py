from django.shortcuts import render, redirect, get_object_or_404
from .forms import ObjetoForm
from .models import Objeto
from clientes.models import Cliente
from django.db.models import Q

def index(request):

    busca_cliente = request.GET.get('busca_cliente', '').strip()
    busca_objeto = request.GET.get('busca_objeto', '').strip()

    clientes = Cliente.objects.none()
    objeto = None

    # --- Pesquisa de clientes ---
    if busca_cliente:

        documento = ''.join(
            caractere for caractere in busca_cliente
            if caractere.isdigit()
        )

        filtro = Q(nome__icontains=busca_cliente)

        if documento and all(
            caractere in '0123456789.-/ '
            for caractere in busca_cliente
        ):
            filtro |= Q(documento__icontains=documento)

        clientes = Cliente.objects.filter(
            filtro,
            ativo=True
        ).order_by('nome')

    # --- Pesquisa de postagens ---
    if busca_objeto:

        try:
            pedido_id = int(busca_objeto)

            if 0 < pedido_id <= 9223372036854775807:
                objeto = Objeto.objects.select_related('cliente').filter(
                    pk=pedido_id,
                    ativo=True
                ).first()

        except ValueError:
            pass

    return render(request, 'objetos/index.html', {
        'busca_cliente': busca_cliente,
        'clientes': clientes,
        'busca_objeto': busca_objeto,
        'objeto': objeto
    })

def editar(request, pk):

    objeto = get_object_or_404(
        Objeto,
        pk=pk,
        ativo=True,
        cliente__ativo=True
    )

    cliente = objeto.cliente

    if request.method == 'POST':
        form = ObjetoForm(request.POST, instance=objeto)

        if form.is_valid():
            form.save()
            return redirect('clientes:dados', pk=cliente.pk)

    else:
        form = ObjetoForm(instance=objeto)

    return render(request, 'objetos/editar.html', {
        'form': form,
        'objeto': objeto,
        'cliente': cliente
    })


def excluir(request, pk):
    objeto = get_object_or_404(Objeto, pk=pk, ativo=True)
    cliente = objeto.cliente

    if request.method == 'POST':
        objeto.ativo = False
        objeto.save(update_fields=['ativo', 'data_atualizacao'])

        if cliente.ativo:
            return redirect('clientes:dados', pk=cliente.pk)

        return redirect('index')

    return render(request, 'objetos/excluir.html', {
        'objeto': objeto,
        'cliente': cliente
    })

def cadastrar(request, cliente_pk):

    cliente = get_object_or_404(
        Cliente,
        pk=cliente_pk,
        ativo=True
    )

    if request.method == 'POST':
        form = ObjetoForm(request.POST)

        if form.is_valid():
            objeto = form.save(commit=False)
            objeto.cliente = cliente
            objeto.save()

            return redirect('clientes:dados', pk=cliente.pk)

    else:
        form = ObjetoForm()

    return render(request, 'objetos/cadastrar.html', {
        'form': form,
        'cliente': cliente
    })

def dados(request, pk):
    objeto = get_object_or_404(
        Objeto.objects.select_related('cliente'),
        pk=pk,
        ativo=True
    )

    return render(request, 'objetos/dados.html', {
        'objeto': objeto,
        'cliente': objeto.cliente
    })