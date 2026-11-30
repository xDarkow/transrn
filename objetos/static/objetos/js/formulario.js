function mascaraCPF(valor) {
    return valor
        .replace(/\D/g, '')
        .slice(0, 11)
        .replace(/(\d{3})(\d)/, '$1.$2')
        .replace(/(\d{3})(\d)/, '$1.$2')
        .replace(/(\d{3})(\d{1,2})$/, '$1-$2');
}

function mascaraCNPJ(valor) {
    return valor
        .replace(/\D/g, '')
        .slice(0, 14)
        .replace(/(\d{2})(\d)/, '$1.$2')
        .replace(/(\d{3})(\d)/, '$1.$2')
        .replace(/(\d{3})(\d)/, '$1/$2')
        .replace(/(\d{4})(\d)/, '$1-$2');
}

function mascaraCEP(valor) {
    return valor
        .replace(/\D/g, '')
        .slice(0, 8)
        .replace(/(\d{5})(\d)/, '$1-$2');
}

function mascaraTelefone(valor) {
    valor = valor.replace(/\D/g, '').slice(0, 11);

    if (valor.length <= 10) {
        return valor
            .replace(/(\d{2})(\d)/, '($1) $2')
            .replace(/(\d{4})(\d)/, '$1-$2');
    }

    return valor
        .replace(/(\d{2})(\d)/, '($1) $2')
        .replace(/(\d{5})(\d)/, '$1-$2');
}

document.addEventListener('DOMContentLoaded', function () {

    const tipoPessoa = document.getElementById('id_tipo_pessoa');
    const documento = document.getElementById('id_documento');
    const cepColeta = document.getElementById('id_cep_coleta');
    const cepEntrega = document.getElementById('id_cep_entrega');
    const telefone = document.getElementById('id_telefone_destinatario');

    function atualizarDocumento() {
        if (tipoPessoa.value === 'PF') {
            documento.value = mascaraCPF(documento.value);
            documento.placeholder = '000.000.000-00';
        } else if (tipoPessoa.value === 'PJ') {
            documento.value = mascaraCNPJ(documento.value);
            documento.placeholder = '00.000.000/0000-00';
        }
    }

    tipoPessoa.addEventListener('change', function () {
        documento.value = '';
        atualizarDocumento();
    });

    documento.addEventListener('input', atualizarDocumento);

    cepColeta.addEventListener('input', function () {
        this.value = mascaraCEP(this.value);
    });

    cepEntrega.addEventListener('input', function () {
        this.value = mascaraCEP(this.value);
    });

    telefone.addEventListener('input', function () {
        this.value = mascaraTelefone(this.value);
    });

    atualizarDocumento();
    cepColeta.value = mascaraCEP(cepColeta.value);
    cepEntrega.value = mascaraCEP(cepEntrega.value);
    telefone.value = mascaraTelefone(telefone.value);

});

function atualizarFrete() {

    const altura = Number(document.getElementById('id_altura').value);
    const largura = Number(document.getElementById('id_largura').value);
    const comprimento = Number(document.getElementById('id_comprimento').value);
    const peso = Number(document.getElementById('id_peso').value);
    const quantidade = Number(document.getElementById('id_quantidade').value);

    const coleta = document.getElementById('id_cidade_coleta').value;
    const entrega = document.getElementById('id_cidade_entrega').value;

    function moeda(valor) {
        return valor.toLocaleString('pt-BR', {
            style: 'currency',
            currency: 'BRL'
        });
    }

    function numero(valor) {
        return valor.toLocaleString('pt-BR', {
            minimumFractionDigits: 2,
            maximumFractionDigits: 6
        });
    }

    // Verificar se os campos necessários são válidos
    const valores = [altura, largura, comprimento, peso, quantidade];

    if (
        valores.some(v => !Number.isFinite(v) || v <= 0) ||
        !Number.isInteger(quantidade) ||
        !coleta || !entrega
    ) {
        document.getElementById('volume_real').textContent = '—';
        document.getElementById('volume_tarifado').textContent = '—';
        document.getElementById('peso_total').textContent = '—';
        document.getElementById('densidade').textContent = '—';
        document.getElementById('valor_rota').textContent = '—';
        document.getElementById('valor_adicional').textContent = '—';
        document.getElementById('descricao_adicional').textContent =
            'Adicional de peso';
        document.getElementById('frete_total').textContent = '—';

        return;
    }

    // Calcular o volume
    const volumeReal =
        (altura * largura * comprimento / 1000000) * quantidade;

    const volumeTarifado = Math.max(1, Math.ceil(volumeReal));

    // Calcular o peso e a densidade
    const pesoTotal = peso * quantidade;
    const densidade = pesoTotal / volumeReal;

    // Definir a tarifa da rota
    const tarifa = coleta === entrega ? 10 : 50;

    // Definir o percentual adicional
    let percentual = 0;

    if (densidade > 80) {
        percentual = 50;
    } else if (densidade > 50) {
        percentual = 20;
    }

    // Calcular os valores
    const valorRota = volumeTarifado * tarifa;
    const valorAdicional = valorRota * percentual / 100;
    const freteTotal = valorRota + valorAdicional + 20;

    // Atualizar o cartão de resumo
    document.getElementById('volume_real').textContent =
        numero(volumeReal) + ' m³';

    document.getElementById('volume_tarifado').textContent =
        volumeTarifado + ' m³';

    document.getElementById('peso_total').textContent =
        numero(pesoTotal) + ' kg';

    document.getElementById('densidade').textContent =
        numero(densidade) + ' kg/m³';

    document.getElementById('valor_rota').textContent =
        moeda(valorRota);

    document.getElementById('descricao_adicional').textContent =
        'Adicional de peso (' + percentual + '%)';

    document.getElementById('valor_adicional').textContent =
        moeda(valorAdicional);

    document.getElementById('frete_total').textContent =
        moeda(freteTotal);
}

document.addEventListener('DOMContentLoaded', function () {

    const camposFrete = [
        'id_altura',
        'id_largura',
        'id_comprimento',
        'id_peso',
        'id_quantidade',
        'id_cidade_coleta',
        'id_cidade_entrega'
    ];

    camposFrete.forEach(function (id) {

        const campo = document.getElementById(id);

        campo.addEventListener('input', atualizarFrete);
        campo.addEventListener('change', atualizarFrete);

    });

    // Atualizar o resumo ao limpar o formulário
    const formulario = document.querySelector('form');

    formulario.addEventListener('reset', function () {
        setTimeout(atualizarFrete, 0);
    });

    // Calcular ao carregar a página
    atualizarFrete();

});