from django.shortcuts import render
from django.views.generic.detail import SingleObjectMixin
from .models import Dept, Emp, Project, ProjectAssignment
from .forms import DeptForm, EmpForm, ProjectForm, ProjectAssignmentForm
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)

def emp_list(request):
    # simple function view that was used previously as the app index.
    # keep it around for the home page /Employee/ if desired; it just renders
    # the same template that now powers the `EmpListView` below.
    emps = Emp.objects.select_related('dept').all()
    depts = Dept.objects.all()
    return render(request, 'Employee/index.html', {'emps': emps, 'depts': depts})

# Dept CRUD
class DeptListView(ListView):
    model = Dept
    context_object_name = 'depts'

class DeptDetailView(DetailView):
    model = Dept

class DeptCreateView(CreateView):
    model = Dept
    form_class = DeptForm
    success_url = reverse_lazy('dept-list')

class DeptUpdateView(UpdateView):
    model = Dept
    form_class = DeptForm
    success_url = reverse_lazy('dept-list')

class DeptDeleteView(DeleteView):
    model = Dept
    success_url = reverse_lazy('dept-list')

# ---------- employee CRUD views ----------
class EmpListView(ListView):
    model = Emp
    context_object_name = 'emps'
    # preload department to avoid N+1
    def get_queryset(self):
        return Emp.objects.select_related('dept').all()


class EmpDetailView(DetailView):
    model = Emp


class EmpCreateView(CreateView):
    model = Emp
    form_class = EmpForm
    success_url = reverse_lazy('emp-list')


class EmpUpdateView(UpdateView):
    model = Emp
    form_class = EmpForm
    success_url = reverse_lazy('emp-list')


class EmpDeleteView(DeleteView):
    model = Emp
    success_url = reverse_lazy('emp-list')

# ---------- project CRUD views ----------
class ProjectListView(ListView):
    model = Project
    context_object_name = 'projects'
    # preload proj_lead to avoid N+1
    def get_queryset(self):
        return Project.objects.select_related('proj_lead').all()


class ProjectDetailView(DetailView):
    model = Project
    # Optionally, add context for assignments
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['assignments'] = ProjectAssignment.objects.filter(project=self.object).select_related('employee')
        return context


class ProjectCreateView(CreateView):
    model = Project
    form_class = ProjectForm
    success_url = reverse_lazy('project-list')


class ProjectUpdateView(UpdateView):
    model = Project
    form_class = ProjectForm
    success_url = reverse_lazy('project-list')


class ProjectDeleteView(DeleteView):
    model = Project
    success_url = reverse_lazy('project-list')

# ---------- project assignment CRUD views ----------
class ProjectAssignmentListView(ListView):
    model = ProjectAssignment
    context_object_name = 'assignments'
    template_name = 'Employee/assignment_list.html'
    # preload related objects
    def get_queryset(self):
        return ProjectAssignment.objects.select_related('employee', 'project').all()


class ProjectAssignmentDetailView(DetailView):
    model = ProjectAssignment
    template_name = 'Employee/assignment_detail.html'


class ProjectAssignmentCreateView(CreateView):
    model = ProjectAssignment
    form_class = ProjectAssignmentForm
    success_url = reverse_lazy('assignment-list')
    template_name = 'Employee/assignment_form.html'


class ProjectAssignmentUpdateView(UpdateView):
    model = ProjectAssignment
    form_class = ProjectAssignmentForm
    success_url = reverse_lazy('assignment-list')
    template_name = 'Employee/assignment_form.html'


class ProjectAssignmentDeleteView(DeleteView):
    model = ProjectAssignment
    success_url = reverse_lazy('assignment-list')
    template_name = 'Employee/assignment_confirm_delete.html'