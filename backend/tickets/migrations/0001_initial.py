# Generated initial migration for Event and Booking.
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
import django.utils.timezone

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='Event', fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('code',models.CharField(max_length=20,unique=True)),('name',models.CharField(max_length=160)),('description',models.TextField(blank=True)),('venue',models.CharField(max_length=180)),('category',models.CharField(choices=[('concert','Concert'),('conference','Conference'),('sports','Sports'),('theatre','Theatre'),('workshop','Workshop'),('other','Other')],max_length=20)),('starts_at',models.DateTimeField()),('ticket_price',models.DecimalField(decimal_places=2,max_digits=10)),('seats_available',models.PositiveIntegerField()),('created_at',models.DateTimeField(auto_now_add=True)),('updated_at',models.DateTimeField(auto_now=True))],options={'ordering':['starts_at']}),
        migrations.CreateModel(name='Booking',fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('tickets',models.PositiveIntegerField()),('total_price',models.DecimalField(decimal_places=2,max_digits=12)),('booked_at',models.DateTimeField(default=django.utils.timezone.now)),('status',models.CharField(choices=[('confirmed','Confirmed'),('cancelled','Cancelled')],default='confirmed',max_length=12)),('event',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='bookings',to='tickets.event')),('user',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='bookings',to=settings.AUTH_USER_MODEL))],options={'ordering':['-booked_at']}),
        migrations.AddIndex(model_name='event',index=models.Index(fields=['starts_at','category'],name='tickets_eve_starts__idx')),
        migrations.AddIndex(model_name='event',index=models.Index(fields=['name','venue'],name='tickets_eve_name_venue_idx')),
        migrations.AddIndex(model_name='booking',index=models.Index(fields=['user','status'],name='tickets_boo_user_id_7a_idx')),
        migrations.AddIndex(model_name='booking',index=models.Index(fields=['event','status'],name='tickets_boo_event_i_2c_idx')),
    ]
