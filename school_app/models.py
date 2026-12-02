from symtable import Class

from django.db import models

# Create your models here.
class Subject(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null = True, blank= True)

    def __str__(self):
        return self.name
class Teacher(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
class ClassGroup(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    classes = models.ManyToManyField(ClassGroup, through='Schedule')

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
class Schedule(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    class_instance = models.ForeignKey(ClassGroup, on_delete=models.CASCADE)
    date = models.DateField()
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    class_instance = models.ForeignKey(ClassGroup, on_delete=models.CASCADE)
    grade = models.DecimalField(max_digits=4, decimal_places=2)