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

document.addEventListener('DOMContentLoaded', function () {

    const tipoPessoa = document.getElementById('id_tipo_pessoa');
    const documento = document.getElementById('id_documento');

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

    atualizarDocumento();

});
