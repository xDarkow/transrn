from django import forms
from .models import Objeto


class ObjetoForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for campo in self.fields.values():
            if isinstance(campo.widget, forms.Select):
                campo.widget.attrs['class'] = 'form-select'
            else:
                campo.widget.attrs['class'] = 'form-control'

    class Meta:
        model = Objeto

        fields = [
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
