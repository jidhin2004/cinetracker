import pymysql
from django.db.backends.base.base import BaseDatabaseWrapper
from django.db.backends.mysql.features import DatabaseFeatures

# Configure pymysql
pymysql.version_info = (2, 2, 1, 'final', 0)
pymysql.install_as_MySQLdb()

# Bypass MariaDB version check for legacy XAMPP support
BaseDatabaseWrapper.check_database_version_supported = lambda self: None

# Disable RETURNING feature which is not supported in MariaDB 10.4
# Monkeypatching DatabaseFeatures property
DatabaseFeatures.can_return_rows_from_bulk_insert = property(lambda self: False)
DatabaseFeatures.can_return_columns_from_insert = property(lambda self: False)
