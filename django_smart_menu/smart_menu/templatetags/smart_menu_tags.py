from django import template
from smart_menu.models import Menu, MenuItem

register = template.Library()

@register.inclusion_tag('smart_menu/draw_menu.html', takes_context=True)
def draw_menu(context, menu_name):
    try:
        request_path = context['request'].path
    except KeyError:
        request_path = '/'

    menu = Menu.objects.get(name=menu_name)
    all_items = MenuItem.objects.filter(menu=menu)

    item_map = {item.pk: item for item in all_items}
    root_items = []

    for item in all_items:
        item.child_items = []

        if item.parent:
            parent = item_map[item.parent_id]
            parent.child_items.append(item)
        else:
            root_items.append(item)

    return {
        'menu_items' : root_items
    }