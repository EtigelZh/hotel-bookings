# Hotel Booking

Сервис бронирования отелей на Django + PostgreSQL.

## Запуск

```bash
git clone <URL_REPOSITORY>
cd hotel-booking
docker compose up -d

Проверить проект:

docker compose exec web python manage.py check

docker compose exec web pytest

## Запуск
Номера
создание номера;
получение списка номеров;
сортировка по цене и дате добавления;
удаление номера вместе со всеми его бронированиями.
Бронирования
создание бронирования;
проверка существования номера;
валидация дат;
получение списка бронирований номера;
сортировка по дате начала;
удаление бронирования.