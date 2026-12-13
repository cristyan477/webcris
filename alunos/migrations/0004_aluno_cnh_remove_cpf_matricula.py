from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("alunos", "0003_aluno_cpf_aluno_matricula"),
    ]

    operations = [
        migrations.AddField(
            model_name="aluno",
            name="cnh",
            field=models.CharField(default="", max_length=15),
            preserve_default=False,
        ),
        migrations.RemoveField(model_name="aluno", name="cpf"),
        migrations.RemoveField(model_name="aluno", name="matricula"),
    ]
