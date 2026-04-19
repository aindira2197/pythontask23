class MigrationSystem:
    def __init__(self):
        self.migrations = []
        self.current_version = 0

    def add_migration(self, migration):
        self.migrations.append(migration)

    def apply_migrations(self):
        for migration in self.migrations:
            if migration.version > self.current_version:
                migration.apply()
                self.current_version = migration.version

class Migration:
    def __init__(self, version):
        self.version = version

    def apply(self):
        pass

class CreateTableMigration(Migration):
    def __init__(self, version, table_name):
        super().__init__(version)
        self.table_name = table_name

    def apply(self):
        print(f"Creating table {self.table_name}")

class AddColumnMigration(Migration):
    def __init__(self, version, table_name, column_name):
        super().__init__(version)
        self.table_name = table_name
        self.column_name = column_name

    def apply(self):
        print(f"Adding column {self.column_name} to table {self.table_name}")

class DropTableMigration(Migration):
    def __init__(self, version, table_name):
        super().__init__(version)
        self.table_name = table_name

    def apply(self):
        print(f"Dropping table {self.table_name}")

class DropColumnMigration(Migration):
    def __init__(self, version, table_name, column_name):
        super().__init__(version)
        self.table_name = table_name
        self.column_name = column_name

    def apply(self):
        print(f"Dropping column {self.column_name} from table {self.table_name}")

migration_system = MigrationSystem()

create_table_migration = CreateTableMigration(1, "users")
add_column_migration = AddColumnMigration(2, "users", "email")
drop_column_migration = DropColumnMigration(3, "users", "email")
drop_table_migration = DropTableMigration(4, "users")

migration_system.add_migration(create_table_migration)
migration_system.add_migration(add_column_migration)
migration_system.add_migration(drop_column_migration)
migration_system.add_migration(drop_table_migration)

migration_system.apply_migrations()