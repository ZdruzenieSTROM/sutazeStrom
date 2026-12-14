# Baseline for the existing Súťaže SQLite schema.

import django.core.validators
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    # These migrations are recorded as applied on the existing STROM database.
    replaces = [
        ('competition', '0001_initial'),
        ('competition', '0002_auto_20230510_1701'),
        ('competition', '0002_event_frozen_results'),
        ('competition', '0003_auto_20230508_2245'),
        ('competition', '0004_auto_20230518_2304'),
    ]

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Event',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(choices=[('LOMIHLAV', 'Lomihlav'), ('MAMUT', 'Mamut')], max_length=100, verbose_name='Názov')),
                ('date', models.DateField(help_text='Formát: RRRR-MM-DD', verbose_name='Dátum konania')),
                ('frozen_results', models.TextField(blank=True, null=True, verbose_name='Zmrznutá výsledkovka')),
                ('team_members', models.PositiveSmallIntegerField(null=True)),
                ('flat_compensation', models.BooleanField(null=True)),
                ('length', models.DurationField(help_text='Formát: HH:MM:SS', verbose_name='Trvanie súťaže')),
                ('started_at', models.DateTimeField(blank=True, help_text='Formát: RRRR-MM-DD-HH:MM:SS', null=True)),
            ],
            options={
                'verbose_name': 'Súťaž',
                'verbose_name_plural': 'Súťaže',
                'get_latest_by': 'date',
            },
        ),
        migrations.CreateModel(
            name='Compensation',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('points', models.DecimalField(decimal_places=2, max_digits=6)),
                ('school_class', models.PositiveSmallIntegerField(validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(9)])),
                ('event', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='competition.event')),
            ],
        ),
        migrations.CreateModel(
            name='ProblemCategory',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100)),
                ('position', models.SmallIntegerField()),
                ('problem_count', models.PositiveSmallIntegerField()),
                ('points', models.DecimalField(decimal_places=2, max_digits=6)),
                ('multiplicative_compensation', models.BooleanField()),
                ('is_problem', models.BooleanField()),
                ('event', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='competition.event')),
            ],
            options={
                'verbose_name_plural': 'problem categories',
            },
        ),
        migrations.CreateModel(
            name='Team',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200)),
                ('number', models.PositiveSmallIntegerField(validators=[django.core.validators.MinValueValidator(100), django.core.validators.MaxValueValidator(999)])),
                ('school', models.CharField(max_length=300)),
                ('event', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='competition.event')),
            ],
        ),
        migrations.CreateModel(
            name='Solution',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('problem_position', models.PositiveSmallIntegerField()),
                ('time', models.DateTimeField(auto_now_add=True)),
                ('problem_category', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='competition.problemcategory')),
                ('team', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='competition.team')),
            ],
            options={
                'get_latest_by': 'time',
            },
        ),
        migrations.CreateModel(
            name='Participant',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('first_name', models.CharField(max_length=100)),
                ('last_name', models.CharField(max_length=100)),
                ('compensation', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='competition.compensation')),
                ('team', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='competition.team')),
            ],
        ),
    ]
