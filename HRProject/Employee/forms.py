from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit, Layout
from django import forms
from .models import Dept, Emp, Project, ProjectAssignment

class DeptForm(forms.ModelForm):
    class Meta:
        model = Dept
        fields = '__all__'  # deptno, dname, loc

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.add_input(Submit('submit', 'Save', css_class='btn-primary'))

class EmpForm(forms.ModelForm):
    class Meta:
        model = Emp
        fields = '__all__'  # Exclude mgr/comm if desired: fields = ['ename', 'job', 'hiredate', 'sal', 'comm', 'deptno']
        widgets = {
            "hiredate": forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.add_input(Submit('submit', 'Save', css_class='btn-primary'))

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        # Exclude the M2M "employees" field because assignments require additional data (date_assigned, role, etc.)
        fields = ['project_name', 'proj_lead', 'project_cost', 'project_start_date', 'project_end_date']
        widgets = {
            'project_start_date': forms.DateInput(attrs={'type': 'date'}),
            'project_end_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.add_input(Submit('submit', 'Save', css_class='btn-primary'))
        self.helper.layout = Layout(
            'project_name',
            'proj_lead',
            'project_cost',
            'project_start_date',
            'project_end_date',
        )

class ProjectAssignmentForm(forms.ModelForm):
    class Meta:
        model = ProjectAssignment
        fields = '__all__'
        widgets = {
            'date_assigned': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.add_input(Submit('submit', 'Save', css_class='btn-primary'))
        self.helper.layout = Layout(
            'employee',
            'project',
            'role',
            'rate',
            'mode_of_payment',
            'date_assigned',
        )