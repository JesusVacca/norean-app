from apps.audit.models import AuditLog


def app_logs(action, entity, member, entity_id = None, description = None):
    try:
        AuditLog.objects.create(
            action=action,
            entity=entity,
            memeber=member,
            entity_id=entity_id,
            description=description,
        )
    except Exception:
        pass