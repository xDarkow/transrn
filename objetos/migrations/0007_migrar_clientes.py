from django.db import migrations


def migrar_clientes(apps, schema_editor):
    Cliente = apps.get_model('clientes', 'Cliente')
    Objeto = apps.get_model('objetos', 'Objeto')

    for objeto in Objeto.objects.all().order_by('-id'):

        documento = ''.join(
            caractere for caractere in objeto.documento
            if caractere.isdigit()
        )

        cliente, criado = Cliente.objects.get_or_create(
            documento=documento,
            defaults={
                'tipo_pessoa': objeto.tipo_pessoa,
                'nome': objeto.nome_cliente,
                'email': objeto.email_cliente,
                'ativo': True,
            }
        )

        objeto.cliente_id = cliente.id
        objeto.save(update_fields=['cliente'])


class Migration(migrations.Migration):

    dependencies = [
        ('clientes', '0001_initial'),
        ('objetos', '0006_objeto_cliente'),
    ]

    operations = [
        migrations.RunPython(
            migrar_clientes,
            migrations.RunPython.noop
        ),
    ]
