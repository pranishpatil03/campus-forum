# Initial database schema for Campus Forum.
import django.core.validators
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import events.models

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name='Profile',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('photo', models.ImageField(blank=True, null=True, upload_to='profiles/', validators=[events.models.validate_profile_image])), ('updated_at', models.DateTimeField(auto_now=True)), ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='profile', to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name='Workshop',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('title', models.CharField(max_length=180)), ('speaker_name', models.CharField(max_length=120)), ('session_date', models.DateField()), ('start_time', models.TimeField()), ('end_time', models.TimeField()), ('venue', models.CharField(max_length=160)), ('seat_limit', models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)])), ('description', models.TextField()), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('created_by', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='workshops', to=settings.AUTH_USER_MODEL))],
            options={'ordering': ['session_date', 'start_time']},
        ),
        migrations.CreateModel(
            name='WorkshopProposal',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('proposed_title', models.CharField(max_length=180)), ('proposed_speaker', models.CharField(max_length=120)), ('preferred_date', models.DateField()), ('proposed_venue', models.CharField(max_length=160)), ('expected_seats', models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)])), ('details', models.TextField()), ('status', models.CharField(choices=[('pending', 'Pending review'), ('approved', 'Approved'), ('declined', 'Declined')], default='pending', max_length=12)), ('submitted_at', models.DateTimeField(auto_now_add=True)), ('submitted_by', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))],
        ),
    ]
