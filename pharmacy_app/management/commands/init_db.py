from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from pharmacy_app.models import Medicine, Employee
from datetime import date, timedelta


class Command(BaseCommand):
    help = 'Initialize database with sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Initializing database...')
        
        # Create admin user
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                password='admin',
                email='admin@pharmacy.com',
                first_name='Admin',
                last_name='User'
            )
            self.stdout.write(self.style.SUCCESS('✓ Admin user created (username: admin, password: admin)'))
        else:
            self.stdout.write(self.style.WARNING('✓ Admin user already exists'))
        
        # Create sample employee
        if not User.objects.filter(username='awa111').exists():
            employee_user = User.objects.create_user(
                username='awa111',
                password='password',
                first_name='Muhammad Awais',
                last_name='Tahir'
            )
            Employee.objects.create(
                user=employee_user,
                cnic='0000000000001',
                contact='+920000000000000'
            )
            self.stdout.write(self.style.SUCCESS('✓ Sample employee created (username: awa111, password: password)'))
        else:
            self.stdout.write(self.style.WARNING('✓ Sample employee already exists'))
        
        # Create sample medicines
        sample_medicines = [
            {
                'name': 'Panadol',
                'price': 5.00,
                'quantity': 100,
                'uses': 'Pain relief, fever reduction',
                'company_name': 'GSK',
                'mfg_date': date.today() - timedelta(days=365),
                'expiry_date': date.today() + timedelta(days=365)
            },
            {
                'name': 'Aspirin',
                'price': 10.00,
                'quantity': 50,
                'uses': 'Pain relief, anti-inflammatory',
                'company_name': 'Bayer',
                'mfg_date': date.today() - timedelta(days=300),
                'expiry_date': date.today() + timedelta(days=400)
            },
            {
                'name': 'Amoxicillin',
                'price': 150.00,
                'quantity': 30,
                'uses': 'Antibiotic for bacterial infections',
                'company_name': 'Abbott',
                'mfg_date': date.today() - timedelta(days=200),
                'expiry_date': date.today() + timedelta(days=500)
            },
            {
                'name': 'Cetirizine',
                'price': 20.00,
                'quantity': 75,
                'uses': 'Antihistamine for allergies',
                'company_name': 'Pfizer',
                'mfg_date': date.today() - timedelta(days=180),
                'expiry_date': date.today() + timedelta(days=550)
            },
            {
                'name': 'Omeprazole',
                'price': 80.00,
                'quantity': 40,
                'uses': 'Reduces stomach acid, treats GERD',
                'company_name': 'AstraZeneca',
                'mfg_date': date.today() - timedelta(days=150),
                'expiry_date': date.today() + timedelta(days=600)
            },
        ]
        
        for med_data in sample_medicines:
            if not Medicine.objects.filter(name=med_data['name']).exists():
                Medicine.objects.create(**med_data)
                self.stdout.write(self.style.SUCCESS(f'✓ Created medicine: {med_data["name"]}'))
        
        self.stdout.write(self.style.SUCCESS('\n✓ Database initialized successfully!'))
        self.stdout.write('\nYou can now login with:')
        self.stdout.write('  Admin: username=admin, password=admin')
        self.stdout.write('  Employee: username=awa111, password=password')
