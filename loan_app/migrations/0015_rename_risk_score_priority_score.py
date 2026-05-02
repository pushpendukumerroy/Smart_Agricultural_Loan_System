# Generated migration to rename risk_score to priority_score

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('loan_app', '0014_add_repayment_approval'),
    ]

    operations = [
        migrations.RenameField(
            model_name='loanapplication',
            old_name='risk_score',
            new_name='priority_score',
        ),
        migrations.AlterField(
            model_name='loanapplication',
            name='priority_score',
            field=models.IntegerField(default=0, help_text='Auto-calculated priority score (0-100)'),
        ),
    ]
