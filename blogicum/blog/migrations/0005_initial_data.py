from django.db import migrations


def create_initial_data(apps, schema_editor):
    Category = apps.get_model('blog', 'Category')
    Location = apps.get_model('blog', 'Location')

    # Создаём категории
    Category.objects.bulk_create([
        Category(title='Новости', slug='novosti', is_published=True),
        Category(title='Блог', slug='blog', is_published=True),
        Category(title='Объявления', slug='obyavleniya', is_published=True),
    ])

    # Создаём местоположения
    Location.objects.bulk_create([
        Location(name='Москва', slug='moskva', is_published=True),
        Location(name='Санкт-Петербург', slug='spb', is_published=True),
        Location(name='Казань', slug='kazan', is_published=True),
    ])


class Migration(migrations.Migration):

    dependencies = [
        ('blog', '0004_location_slug_post_slug_alter_category_slug'),
    ]

    operations = [
        migrations.RunPython(create_initial_data),
    ]
