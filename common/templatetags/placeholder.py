from django import template

register = template.Library()


@register.filter
def placeholder(value, placed_text):
    value.field.widget.attrs['placeholder'] = placed_text
    return value
