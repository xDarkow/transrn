from django import forms
from .models import Cliente
from validate_docbr import CPF, CNPJ


class ClienteForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for campo in self.fields.values():
            if isinstance(campo.widget, forms.Select):
                campo.widget.attrs['class'] = 'form-select'
            else:
                campo.widget.attrs['class'] = 'form-control'

        # Bloquear tipo de pessoa e documento na edição
        if self.instance.pk:
            self.fields['tipo_pessoa'].disabled = True
            self.fields['documento'].disabled = True

            self.fields['tipo_pessoa'].widget.attrs['class'] += ' bg-light'
            self.fields['documento'].widget.attrs['class'] += ' bg-light'

    def clean_documento(self):
        documento = self.cleaned_data['documento']
        tipo_pessoa = self.cleaned_data.get('tipo_pessoa')

        documento = ''.join(
            caractere for caractere in documento
            if caractere.isdigit()
        )

        if tipo_pessoa == 'PF':
            if not CPF().validate(documento):
                raise forms.ValidationError('CPF inválido.')

        elif tipo_pessoa == 'PJ':
            if not CNPJ().validate(documento):
                raise forms.ValidationError('CNPJ inválido.')

        return documento

    class Meta:
        model = Cliente

        fields = [
            'tipo_pessoa',
            'documento',
            'nome',
            'email',
        ]

        labels = {
            'tipo_pessoa': 'Tipo de pessoa',
            'documento': 'CPF/CNPJ',
            'nome': 'Nome do cliente',
            'email': 'E-mail',
        }
