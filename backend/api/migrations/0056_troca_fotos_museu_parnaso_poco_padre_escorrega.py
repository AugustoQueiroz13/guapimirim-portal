from django.db import migrations


def trocar(apps, schema_editor):
    Turismo = apps.get_model('api', 'Turismo')
    TurismoFoto = apps.get_model('api', 'TurismoFoto')
    museu = Turismo.objects.filter(slug='museu-von-martius-e-centro-de-visitantes').first()
    parnaso = Turismo.objects.filter(slug='sede-guapimirim-do-parnaso').first()
    if museu and parnaso:
        foto_museu, credito_museu = museu.foto, museu.credito_foto
        foto_parnaso, credito_parnaso = parnaso.foto, parnaso.credito_foto
        museu.foto, museu.credito_foto = foto_parnaso, credito_parnaso
        parnaso.foto, parnaso.credito_foto = foto_museu, credito_museu
        museu.save()
        parnaso.save()
        fotos_museu = list(TurismoFoto.objects.filter(turismo=museu))
        fotos_parnaso = list(TurismoFoto.objects.filter(turismo=parnaso))
        for f in fotos_museu:
            f.turismo = parnaso
            f.save()
        for f in fotos_parnaso:
            f.turismo = museu
            f.save()
    Turismo.objects.filter(slug='poco-do-padre').update(nome='Poço do Padre / Escorrega')


class Migration(migrations.Migration):
    dependencies = [('api', '0055_cadastra_acai_favorito')]
    operations = [migrations.RunPython(trocar, migrations.RunPython.noop)]
