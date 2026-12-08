from django.core.management import call_command
from django.core.management.base import BaseCommand
from core.models import Service


class Command(BaseCommand):
    help = "Veritabanı boşsa mevcut başlangıç verilerini (hizmetler, projeler, yorumlar, admin) yükler."

    def handle(self, *args, **options):
        if Service.objects.exists():
            self.stdout.write("Veritabanı zaten dolu, başlangıç verisi yüklenmedi.")
            return

        self.stdout.write("Veritabanı boş, başlangıç verileri yükleniyor...")
        call_command("loaddata", "initial_data.json")
        self.stdout.write(self.style.SUCCESS("Başlangıç verileri başarıyla yüklendi."))
