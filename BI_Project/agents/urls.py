from django.urls import path
from .views import AgentExecuteView

urlpatterns = [
    path("execute/", AgentExecuteView.as_view()),
]
