from django.db import models

class Dept(models.Model):
    deptno = models.AutoField(primary_key=True)
    dname = models.CharField(max_length=100)
    loc = models.CharField(max_length=100)

    def __str__(self):
        return self.dname


class Emp(models.Model):
    empno = models.AutoField(primary_key=True)
    ename = models.CharField(max_length=100)
    job = models.CharField(max_length=100)
    sal = models.DecimalField(max_digits=10, decimal_places=2)
    dept = models.ForeignKey(Dept, on_delete=models.CASCADE)

    def __str__(self):
        return self.ename


class Project(models.Model):
    project_id = models.AutoField(primary_key=True)
    project_name = models.CharField(max_length=200)
    proj_lead = models.ForeignKey(Emp, on_delete=models.CASCADE, related_name='led_projects')
    project_cost = models.DecimalField(max_digits=15, decimal_places=2)
    project_start_date = models.DateField()
    project_end_date = models.DateField()

    employees = models.ManyToManyField(Emp, through='ProjectAssignment', related_name='assigned_projects')

    def __str__(self):
        return self.project_name


class ProjectAssignment(models.Model):
    MODE_CHOICES = [
        ('hourly', 'Hourly'),
        ('monthly', 'Monthly'),
        ('contractual', 'Contractual'),
        ('consultancy', 'Consultancy'),
    ]

    employee = models.ForeignKey(Emp, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    date_assigned = models.DateField()
    role = models.CharField(max_length=100)
    rate = models.DecimalField(max_digits=10, decimal_places=2)
    mode_of_payment = models.CharField(max_length=20, choices=MODE_CHOICES)

    class Meta:
        unique_together = ('employee', 'project')  # Assuming one assignment per emp-project

    def __str__(self):
        return f"{self.employee} - {self.project} ({self.role})"