from django.core.management.base import BaseCommand
from app.models import subject


class Command(BaseCommand):
    help = 'Create default subjects for the school'

    def handle(self, *args, **options):
        subjects_data = [
            {'name': 'Mathematics', 'code': 'MATH'},
            {'name': 'English', 'code': 'ENG'},
            {'name': 'Science', 'code': 'SCI'},
            {'name': 'Social Studies', 'code': 'SS'},
            {'name': 'Hindi', 'code': 'HIN'},
            {'name': 'Computer Science', 'code': 'CS'},
        ]

        for subj in subjects_data:
            obj, created = subject.objects.get_or_create(
                code=subj['code'],
                defaults={'name': subj['name']}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created subject: {subj["name"]}'))
            else:
                self.stdout.write(f'Subject {subj["name"]} already exists')

        self.stdout.write(self.style.SUCCESS('Subjects creation completed'))
