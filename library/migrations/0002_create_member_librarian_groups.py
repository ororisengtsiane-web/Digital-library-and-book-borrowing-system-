
from django.db import migrations


def create_groups_and_permissions(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    ContentType = apps.get_model("contenttypes", "ContentType")

    database = schema_editor.connection.alias

    models = ["book", "author", "category", "publisher"]

    member_group, _ = Group.objects.using(database).get_or_create(
        name="Member"
    )

    librarian_group, _ = Group.objects.using(database).get_or_create(
        name="Librarian"
    )

    member_permissions = []
    librarian_permissions = []

    for model_name in models:
        content_type, _ = ContentType.objects.using(database).get_or_create(
            app_label="library",
            model=model_name,
        )

        for action in ["add", "change", "delete", "view"]:
            permission, _ = Permission.objects.using(database).get_or_create(
                content_type=content_type,
                codename=f"{action}_{model_name}",
                defaults={
                    "name": f"Can {action} {model_name}",
                },
            )

            librarian_permissions.append(permission.pk)

            if action == "view":
                member_permissions.append(permission.pk)

    member_group.permissions.set(member_permissions)
    librarian_group.permissions.set(librarian_permissions)


def remove_groups(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    database = schema_editor.connection.alias

    Group.objects.using(database).filter(
        name__in=["Member", "Librarian"]
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("library", "0001_initial"),
        ("auth", "0012_alter_user_first_name_max_length"),
        ("contenttypes", "0002_remove_content_type_name"),
    ]

    operations = [
        migrations.RunPython(
            create_groups_and_permissions,
            remove_groups,
        ),
    ]
