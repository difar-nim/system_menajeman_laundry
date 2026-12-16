from abc import ABC, abstractmethod
from flask import render_template


class BaseView(ABC):
    @abstractmethod
    def render_dashboard(self, context: dict):
        pass


class WebView(BaseView):
    def __init__(self, template_name: str = "index.html"):
        self.__template_name = template_name

    def render_dashboard(self, context: dict):
        return render_template(self.__template_name, **context)