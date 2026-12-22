# films/templatetags/film_tags.py
from django import template
import datetime

from films.models import Film

register = template.Library()


@register.simple_tag
def current_year():
    return datetime.date.today().year


@register.inclusion_tag('films/includes/latest_films.html')
def latest_films(count=3):
    films = Film.objects.recent(count)  # используем менеджер
    return {'films': films}

@register.inclusion_tag('films/includes/nav.html', takes_context=True)
def nav_menu(context):
    """Рендерит навигацию с выделением активного раздела."""
    request = context['request']
    return {
        'current_path': request.path,
    }