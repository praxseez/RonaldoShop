# Гайд по запуску проекта

### Для запуска проекта необходимо иметь установленный Docker на компьютере.

### Docker должен быть установлен и запущен (значок кита в трее). Проверьте в терминале: docker --version

### В терминале, находясь в папке проекта, запустить контейнер с базой данных: docker compose up -d db

### Дождитесь, пока контейнер базы данных запустится (10–30 секунд). Проверить статус: docker compose ps

## Сначала создайте базу данных: docker compose exec db /opt/mssql-tools18/bin/sqlcmd -S localhost -U sa -P "MyprojectPassword123!" -C -Q "CREATE DATABASE [ronaldashop];"

## Восстановить базу из дампа: docker compose exec db /opt/mssql-tools18/bin/sqlcmd -S localhost -U sa -P "MyprojectPassword123!" -C -Q "RESTORE DATABASE [ronaldashop] FROM DISK = N'/var/opt/mssql/backup/ronaldashop.bak' WITH REPLACE, MOVE 'ronaldashop' TO '/var/opt/mssql/data/ronaldashop.mdf', MOVE 'ronaldashop_log' TO '/var/opt/mssql/data/ronaldashop_log.ldf';"

### После того как база восстановлена, запустите проект и не закрывайте терминал: docker compose up --build

### Сайт будет доступен по ссылке: http://localhost:8000

### Панель админа:
### email: admin@mail.ru
### password: 1234