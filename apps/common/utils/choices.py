from django.db import models

class DocumentType(models.TextChoices):
    CC = "CC", "Cédula de Ciudadanía"
    TI = "TI", "Tarjeta de Identidad"
    RC = "RC", "Registro Civil"
    CE = "CE", "Cédula de Extranjería"
    PA = "PA", "Pasaporte"
    NIT = "NIT", "Número de Identificación Tributaria"
    PPT = "PPT", "Permiso por Protección Temporal"
    PEP = "PEP", "Permiso Especial de Permanencia"



class BaseRole(models.TextChoices):
    STUDENT = "Estudiante", "Estudiante"
    TEACHER = "Docente", "Docente"
    ADMIN = "Administrador", "Administrador"
    SUPER_ADMIN = "Super administrador", "Super administrador"


class InventoryStatus(models.TextChoices):
    NEW = "Nuevo", "Nuevo"
    GOOD = "Buen estado", "Buen estado"
    AVAILABLE = "Disponible", "Disponible"
    MAINTENANCE = "Mantenimiento", "Mantenimiento"
    DAMAGED = "Mal estado", "Mal estado"
    LOST = "Extraviado", "Extraviado"
    DISCARDED = "Desechado", "Desechado"



class AuditAction(models.TextChoices):
    CREATE = "CREATE", "Creación"
    UPDATE = "UPDATE", "Actualización"
    DELETE = "DELETE", "Eliminación"
    LOGIN = "LOGIN", "Inicio de sesión"
    LOGOUT = "LOGOUT", "Cierre de sesión"
    ASSIGN = "ASSIGN", "Asignación"
    UNASSIGN = "UNASSIGN", "Desasignación"
    EXPORT = "EXPORT", "Exportación de datos"


class ReportStatus(models.TextChoices):
    PENDING = "Pendiente", "Pendiente"
    IN_PROGRESS = "En Progreso", "En progreso"
    RESOLVED = "Resuelto", "Resuelto"
    REJECTED = "Rechazado", "Rechazado"
    CLOSED = "Cerrado", "Cerrado"



class ProjectModels(models.TextChoices):
    MEMBER = 'Usuarios', 'Usuarios'
    STUDENT_PROFILE = 'Perfil de estudiantes', 'Perfil de estudiantes'
    TEACHER_PROFILE = 'Perfil de docentes', 'Perfil de docentes'
    REPORT = 'Reportes', 'Reportes'
    CLASSROOM = 'Aulas', 'Aulas'
    ELECTRONIC_DEVICE = 'Dispositivos electrónicos', 'Dispositivos electrónicos'
    FURNITURE = 'Mobiliario', 'Mobiliario'
    INVENTORY_ITEM = 'Ítems de inventario', 'Ítems de inventario'
    APP_CONFIG = 'Configuración de la aplicación', 'Configuración de la aplicación'



class ContractType(models.TextChoices):
    FULL_TIME = 'FT', 'Tiempo completo'
    PART_TIME = 'PT', 'Medio tiempo'
    TEMPORARY = 'CT', 'Contrato temporal'
    INDEFINITE = 'IN', 'Indefinido'
    OTHER = 'OT', 'Otro'


class SubjectChoices(models.TextChoices):
    # --- ÁREA DE LENGUA Y COMUNICACIÓN ---
    SPANISH = 'Lengua Castellana', 'Lengua Castellana'
    ENGLISH = 'Inglés', 'Inglés'
    LITERATURE = 'Literatura', 'Literatura'

    # --- ÁREA DE MATEMÁTICAS ---
    MATH = 'Matemáticas', 'Matemáticas'
    GEOMETRY = 'Geometría', 'Geometría'
    STATISTICS = 'Estadística', 'Estadística'

    # --- CIENCIAS NATURALES ---
    SCIENCE = 'Ciencias Naturales', 'Ciencias Naturales'
    BIOLOGY = 'Biología', 'Biología'
    CHEMISTRY = 'Química', 'Química'
    PHYSICS = 'Física', 'Física'

    # --- CIENCIAS SOCIALES ---
    SOCIAL_STUDIES = 'Ciencias Sociales', 'Ciencias Sociales'
    HISTORY = 'Historia', 'Historia'
    GEOGRAPHY = 'Geografía', 'Geografía'
    CIVIC_EDUCATION = 'Cátedra de la Paz / Educación Cívica', 'Cátedra de la Paz / Educación Cívica'

    # --- TECNOLOGÍA Y ARTE ---
    TECHNOLOGY = 'Tecnología e Informática', 'Tecnología e Informática'
    ART = 'Educación Artística', 'Educación Artística'
    MUSIC = 'Educación Musical', 'Educación Musical'

    # --- EDUCACIÓN FÍSICA Y DESARROLLO PERSONAL ---
    PE = 'Educación Física', 'Educación Física'
    ETHICS = 'Ética y Valores', 'Ética y Valores'
    RELIGION = 'Educación Religiosa', 'Educación Religiosa'
    PERSONAL_DEV = 'Proyecto de Vida', 'Proyecto de Vida'

    # --- OTROS / ELECTIVAS ---
    ENTREPRENEURSHIP = 'Emprendimiento', 'Emprendimiento'
    ENVIRONMENT = 'Educación Ambiental', 'Educación Ambiental'
    COMPUTER_SCIENCE = 'Programación / Robótica', 'Programación / Robótica'
    OTHER = 'Otra', 'Otra'

