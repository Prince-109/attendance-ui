from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_attendance_check_in_lat_attendance_check_in_lng_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='guard',
            name='user',
            field=models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='auth.user'),
        ),
    ]
