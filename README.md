# Практична робота №5. Docker

Калькулятор кредиту (варіант 7). Параметри передаються через змінні середовища:
`AMOUNT` (сума), `RATE` (річна ставка, %), `MONTHS` (термін у місяцях).

```
docker build -t myapp .
docker run --name mycontainer -e AMOUNT=100000 -e RATE=12 -e MONTHS=24 myapp
docker logs mycontainer
```
