from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from app.models import student as Student, subject as Subject, Marks
import secrets
import string
import csv


def random_password(length=10):
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))


class Command(BaseCommand):
    help = 'Seed the database with fake student users (and optional marks).'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=30, help='Number of students to create')
        parser.add_argument('--class-name', type=str, default='10A', help='Class value for students')
        parser.add_argument('--create-marks', action='store_true', help='Also create random marks for all subjects')

    def handle(self, *args, **options):
        count = options['count']
        class_name = options['class_name']
        create_marks = options['create_marks']

        subjects = list(Subject.objects.all())
        if not subjects:
            self.stdout.write(self.style.ERROR('No subjects found. Run create_subjects management command first.'))
            return

        filename = 'student_seed.csv'
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['roll_number', 'first_name', 'last_name', 'email', 'password'])

            for i in range(1, count + 1):
                roll = f'S{i:03d}'
                first = f'Student{i:02d}'
                last = 'Test'
                email = f'{first.lower()}{i}@gmail.com'
                password = random_password(10)

                # create user
                if User.objects.filter(username=roll).exists():
                    self.stdout.write(self.style.WARNING(f'User {roll} already exists, skipping'))
                    continue

                user = User.objects.create_user(username=roll, email=email, first_name=first, last_name=last)
                user.set_password(password)
                user.save()

                stud = Student.objects.create(user=user, roll_number=roll, class_field=class_name)

                if create_marks:
                    for subj in subjects:
                        m = Marks.objects.create(student=stud, subject=subj, marks=secrets.choice(range(40, 101)))
                        m.save()

                writer.writerow([roll, first, last, email, password])
                self.stdout.write(self.style.SUCCESS(f'Created {roll} -> {email} / {password}'))

        self.stdout.write(self.style.SUCCESS(f'Done. Credentials written to {filename}'))
