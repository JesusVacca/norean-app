from django import template

register = template.Library()

@register.filter(name='has_perm')
def has_perm(user, perm_name) -> bool:
    return user.has_perm(perm_name)

@register.filter(name='can_view_any_member')
def can_view_any_member(user):
    return any([user.has_perm('listar_perfil_estudiante'),user.has_perm('listar_usuario'),user.has_perm('listar_perfil_docente')])