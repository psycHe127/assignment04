from django.db import migrations
import datetime


def create_initial_data(apps, schema_editor):
    Author = apps.get_model('library', 'Author')
    Category = apps.get_model('library', 'Category')
    Book = apps.get_model('library', 'Book')

    authors = [
        Author.objects.create(name='Jane Austen'),
        Author.objects.create(name='George Orwell'),
        Author.objects.create(name='Harper Lee'),
    ]

    categories = [
        Category.objects.create(name='Classics'),
        Category.objects.create(name='Fiction'),
        Category.objects.create(name='Dystopian'),
    ]

    book1 = Book.objects.create(title='Pride and Prejudice', author=authors[0], published=datetime.date(1813, 1, 28))
    book1.categories.add(categories[0], categories[1])

    book2 = Book.objects.create(title='1984', author=authors[1], published=datetime.date(1949, 6, 8))
    book2.categories.add(categories[1], categories[2])

    book3 = Book.objects.create(title='To Kill a Mockingbird', author=authors[2], published=datetime.date(1960, 7, 11))
    book3.categories.add(categories[0], categories[1])


def remove_initial_data(apps, schema_editor):
    Author = apps.get_model('library', 'Author')
    Category = apps.get_model('library', 'Category')
    Book = apps.get_model('library', 'Book')
    Book.objects.all().delete()
    Category.objects.all().delete()
    Author.objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [
        ('library', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_initial_data, remove_initial_data),
    ]


