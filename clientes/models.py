from django.db import models


class Cliente(models.Model):

    TIPO_PESSOA_CHOICES = [
        ('PF', 'Pessoa Física'),
        ('PJ', 'Pessoa Jurídica'),
    ]

    tipo_pessoa = models.CharField(
        max_length=2,
        choices=TIPO_PESSOA_CHOICES
    )

    documento = models.CharField(
        max_length=18,
        unique=True
    )

    nome = models.CharField(max_length=200)

    email = models.EmailField()

    ativo = models.BooleanField(default=True)

    data_criacao = models.DateTimeField(auto_now_add=True)

    data_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nome

    @property
    def documento_formatado(self):

        documento = self.documento

        if self.tipo_pessoa == 'PF' and len(documento) == 11:
            return (
                f"{documento[:3]}."
                f"{documento[3:6]}."
                f"{documento[6:9]}-"
                f"{documento[9:]}"
            )

        if self.tipo_pessoa == 'PJ' and len(documento) == 14:
            return (
                f"{documento[:2]}."
                f"{documento[2:5]}."
                f"{documento[5:8]}/"
                f"{documento[8:12]}-"
                f"{documento[12:]}"
            )

        return documento
