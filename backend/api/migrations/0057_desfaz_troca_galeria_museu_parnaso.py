from django.db import migrations


def desfazer(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    TurismoFoto = apps.get_model('api', 'TurismoFoto')
    museu = Turismo.objects.filter(slug='museu-von-martius-e-centro-de-visitantes').first()
    parnaso = Turismo.objects.filter(slug='sede-guapimirim-do-parnaso').first()
    if museu and parnaso:
        fotos_museu = list(TurismoFoto.objects.filter(turismo=museu))
        fotos_parnaso = list(TurismoFoto.objects.filter(turismo=parnaso))
        for f in fotos_museu:
            f.turismo = parnaso
            f.save()
        for f in fotos_parnaso:
            f.turismo = museu
            f.save()


class Migration(migrations.Migration):
    dependencies = [('api', '0056_troca_fotos_museu_parnaso_poco_padre_escorrega')]
    operations = [migrations.RunPython(desfazer, migrations.RunPython.noop)]
