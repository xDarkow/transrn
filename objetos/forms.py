from django import forms
from .models import Objeto
from validate_docbr import CPF, CNPJ


class ObjetoForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for campo in self.fields.values():

            if isinstance(campo.widget, forms.Select):
                campo.widget.attrs['class'] = 'form-select'
            else:
                campo.widget.attrs['class'] = 'form-control'

    def clean(self):
        cleaned_data = super().clean()

        tipo_pessoa = cleaned_data.get('tipo_pessoa')
        documento = cleaned_data.get('documento')

        if tipo_pessoa and documento:

            if tipo_pessoa == 'PF':
                if not CPF().validate(documento):
                    self.add_error('documento', 'CPF inválido.')

            elif tipo_pessoa == 'PJ':
                if not CNPJ().validate(documento):
                    self.add_error('documento', 'CNPJ inválido.')

        return cleaned_data

    class Meta:
        model = Objeto

        fields = [
            'tipo_pessoa',
            'documento',
            'nome_cliente',
            'email_cliente',

            'peso',
            'altura',
            'largura',
            'comprimento',
            'quantidade',

            'rua_coleta',
            'numero_coleta',
            'complemento_coleta',
            'cep_coleta',
            'cidade_coleta',
            'bairro_coleta',

            'rua_entrega',
            'numero_entrega',
            'complemento_entrega',
            'cep_entrega',
            'cidade_entrega',
            'bairro_entrega',

            'destinatario',
            'telefone_destinatario',
        ]
