from django.db import migrations


def ajustar_esquema(apps, schema_editor):
    if schema_editor.connection.vendor != "sqlite":
        return

    with schema_editor.connection.cursor() as cursor:
        cursor.execute('PRAGMA table_info("professor_professor")')
        colunas = {linha[1] for linha in cursor.fetchall()}

        if "telefone" in colunas and "tel" not in colunas:
            cursor.execute(
                'ALTER TABLE "professor_professor" '
                'RENAME COLUMN "telefone" TO "tel"'
            )

        if "disciplina" in colunas:
            cursor.execute(
                'ALTER TABLE "professor_professor" '
                'DROP COLUMN "disciplina"'
            )


class Migration(migrations.Migration):
    dependencies = [
        ("professor", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(ajustar_esquema, migrations.RunPython.noop),
    ]
