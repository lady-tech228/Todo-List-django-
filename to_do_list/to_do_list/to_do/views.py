from django.views.generic.list import ListView
from .models import Task
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from .models import Task
# Create your views here.
class TaskListView(ListView):
    model = Task
    context_object_name = 'tasks'
    

class TaskCreateView(CreateView):
    model = Task
    fields = ['title', 'description', 'completed']
    success_url = reverse_lazy('tasks')    
    template_name = 'to_do/task_form.html'
    
