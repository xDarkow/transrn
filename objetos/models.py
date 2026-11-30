from django.db import models
from django.core.validators import MinValueValidator, RegexValidator
from decimal import Decimal
from math import ceil

class Objeto(models.Model):

    # --- Dados do cliente ---
    TIPO_PESSOA_CHOICES = [
        ('PF', 'Pessoa Física'),
        ('PJ', 'Pessoa Jurídica'),
    ]

    tipo_pessoa = models.CharField(
        max_length=2,
        choices=TIPO_PESSOA_CHOICES,
        verbose_name='Tipo de pessoa'
    )

    documento = models.CharField(
        max_length=18,
        verbose_name='CPF/CNPJ'
    )

    nome_cliente = models.CharField(
        max_length=150,
        verbose_name='Nome do cliente'
    )

    email_cliente = models.EmailField(
        blank=True,
        verbose_name='E-mail'
    )

    # --- Informações do objeto ---
    peso = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name='Peso (kg)',
        validators=[MinValueValidator(Decimal('0.01'))]
    )

    altura = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name='Altura (cm)',
        validators=[MinValueValidator(Decimal('0.01'))]
    )

    largura = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name='Largura (cm)',
        validators=[MinValueValidator(Decimal('0.01'))]
    )

    comprimento = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name='Comprimento (cm)',
        validators=[MinValueValidator(Decimal('0.01'))]
    )

    quantidade = models.PositiveIntegerField(
        verbose_name='Quantidade de pacotes',
        validators=[MinValueValidator(1)]
    )

    # --- Endereço de coleta ---
    CIDADES_CHOICES = [
        ('Natal', 'Natal'),
        ('Caico', 'Caicó'),
        ('Mossoro', 'Mossoró'),
    ]
    rua_coleta = models.CharField(max_length=150, verbose_name='Rua')
    numero_coleta = models.CharField(max_length=20, verbose_name='Número')
    complemento_coleta = models.CharField(max_length=100, blank=True, verbose_name='Complemento')
    cep_coleta = models.CharField(max_length=9, verbose_name='CEP', validators=[
    RegexValidator(
        regex=r'^[0-9]{5}-?[0-9]{3}$',
        message='Informe um CEP válido com 8 dígitos.'
    )
    ])
    cidade_coleta = models.CharField(max_length=100, choices=CIDADES_CHOICES, verbose_name='Cidade')
    bairro_coleta = models.CharField(max_length=100, verbose_name='Bairro')
    

    # --- Endereço de entrega ---
    rua_entrega = models.CharField(max_length=150, verbose_name='Rua')
    numero_entrega = models.CharField(max_length=20, verbose_name='Número')
    complemento_entrega = models.CharField(max_length=100, blank=True, verbose_name='Complemento')
    cep_entrega = models.CharField(max_length=9, verbose_name='CEP', validators=[
    RegexValidator(
        regex=r'^[0-9]{5}-?[0-9]{3}$',
        message='Informe um CEP válido com 8 dígitos.'
    )
    ])
    cidade_entrega = models.CharField(max_length=100, choices=CIDADES_CHOICES, verbose_name='Cidade')
    bairro_entrega = models.CharField(max_length=100, verbose_name='Bairro')

    # --- Destinatário ---
    destinatario = models.CharField(max_length=150)
    telefone_destinatario = models.CharField(max_length=20, validators=[
    RegexValidator(
        regex=r'^(?:[0-9]{10,11}|\([0-9]{2}\) [0-9]{4,5}-[0-9]{4})$',
        message='Informe um telefone válido com DDD.'
    )
    ])

    # --- Frete ---
    valor_frete = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00
    )

    # --- Datas ---
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)

    def calcular_frete(self):

        # Calcular o volume real em metros cúbicos
        volume_unitario = (
            self.altura * self.largura * self.comprimento
        ) / Decimal('1000000')

        volume_total = volume_unitario * self.quantidade

        # Arredondar o volume para cima
        volume_tarifado = max(1, ceil(volume_total))

        # Calcular o peso total e a densidade
        peso_total = self.peso * self.quantidade
        densidade = peso_total / volume_total

        # Definir a tarifa da rota
        if self.cidade_coleta == self.cidade_entrega:
            tarifa = Decimal('10.00')
        else:
            tarifa = Decimal('50.00')

        # Definir o multiplicador de peso
        if densidade <= 50:
            multiplicador = Decimal('1.00')
        elif densidade <= 80:
            multiplicador = Decimal('1.20')
        else:
            multiplicador = Decimal('1.50')

        # Calcular o valor final
        valor_frete = (
            volume_tarifado * tarifa * multiplicador
        ) + Decimal('20.00')

        return valor_frete.quantize(Decimal('0.01'))
    
    def save(self, *args, **kwargs):
        self.valor_frete = self.calcular_frete()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nome_cliente} - Objeto {self.id}"
