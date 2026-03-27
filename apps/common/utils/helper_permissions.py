from apps.common.utils import ProjectModels

PERMISSION_MAPPING = {
    ProjectModels.MEMBER: {
        'crear_usuario': 'Puede crear usuarios',
        'listar_usuario': 'Puede ver listado de usuarios',
        'editar_usuario': 'Puede editar usuarios',
        'desactivar_usuario': 'Puede desactivar usuarios',
        'crear_super_usuarios': 'Puede crear super usuarios',
    },
    ProjectModels.STUDENT_PROFILE: {
        'listar_perfil_estudiante': 'Puede ver listado de perfiles de estudiantes',
        'editar_perfil_estudiante': 'Puede editar perfil de estudiantes',
    },
    ProjectModels.TEACHER_PROFILE: {
        'listar_perfil_docente': 'Puede ver listado de perfiles de docentes',
        'editar_perfil_docente': 'Puede editar perfil de docentes',
    },
    ProjectModels.REPORT: {
        'crear_reporte': 'Puede crear reportes',
        'listar_reporte': 'Puede ver listado de reportes',
        'editar_reporte': 'Puede editar reportes',
        'eliminar_reporte': 'Puede eliminar reportes',
        'resolver_reporte': 'Puede marcar reportes como resueltos',
    },
    ProjectModels.CLASSROOM: {
        'crear_aula': 'Puede crear aulas',
        'listar_aula': 'Puede ver listado de aulas',
        'editar_aula': 'Puede editar aulas',
        'eliminar_aula': 'Puede eliminar aulas',
    },
    ProjectModels.ELECTRONIC_DEVICE: {
        'crear_dispositivo': 'Puede crear dispositivos electrónicos',
        'listar_dispositivo': 'Puede ver listado de dispositivos electrónicos',
        'editar_dispositivo': 'Puede editar dispositivos electrónicos',
        'eliminar_dispositivo': 'Puede eliminar dispositivos electrónicos',
    },
    ProjectModels.FURNITURE: {
        'crear_mueble': 'Puede crear mobiliario',
        'listar_mueble': 'Puede ver listado de mobiliario',
        'editar_mueble': 'Puede editar mobiliario',
        'eliminar_mueble': 'Puede eliminar mobiliario',
    },
    ProjectModels.INVENTORY_ITEM: {
        'crear_item_inventario': 'Puede crear ítems de inventario',
        'listar_item_inventario': 'Puede ver listado de ítems de inventario',
        'editar_item_inventario': 'Puede editar ítems de inventario',
        'eliminar_item_inventario': 'Puede eliminar ítems de inventario',
    },
    ProjectModels.APP_CONFIG: {
        'ver_configuracion': 'Puede ver configuración de la aplicación',
        'editar_configuracion': 'Puede editar configuración de la aplicación',
        'restablecer_configuracion': 'Puede restablecer configuración por defecto',
    },
}
