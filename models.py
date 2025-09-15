from django.db import models

# Create your models here.
class AdmissionInfo(models.Model):
    deadline = models.CharField(max_length=100)
    message = models.TextField()
    pdf = models.FileField(upload_to='prospectus/')

class ExamSchedule(models.Model):
    subject = models.CharField(max_length=100)
    date = models.DateField()
    pdf = models.FileField(upload_to='exam_timetable/')

class Event(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()
    details = models.TextField()

class Scholarship(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

class LibraryInfo(models.Model):
    hours = models.CharField(max_length=100)
    rules = models.TextField()

class HostelInfo(models.Model):
    details = models.TextField()

class DepartmentContact(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()

class Complaint(models.Model):
    category = models.CharField(max_length=100)
    message = models.TextField()
    status = models.CharField(max_length=50, default='Pending')

class Syllabus(models.Model):
    course_name = models.CharField(max_length=100)
    pdf = models.FileField(upload_to='syllabus/')