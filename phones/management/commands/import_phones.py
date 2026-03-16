import csv

from django.core.management.base import BaseCommand
from phones.models import Phone
from django.utils.text import slugify
from datetime import datetime

class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument('drop_in_db', nargs='+')

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as f:
            phones = list(csv.DictReader(f, delimiter=';'))

        for phone in phones:
            i = int(phone['id'])
            s = str(phone['name'])
            p = int(phone['price'])
            im = str(phone['image'])
            rd = datetime.strptime(phone['release_date'], "%Y-%m-%d")
            le = bool(phone['lte_exists'])
            sl = str(slugify(phone['name']))
            d = str(phone['desc'])
            Phone.objects.create(
                id=i,
                name=s,
                price=p,
                image=im,
                release_date=rd,
                lte_exists=le,
                slug=sl,
                desc=d)
