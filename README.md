# Baozi Store - API REST

Trabalho de Desenvolvimento Web Back-End (Java, Spring Boot, Spring Data JPA, H2/MySQL).

## Como rodar
Requer Java 21 e Maven.

    mvn spring-boot:run

A API sobe em http://localhost:8080 com banco H2 em arquivo (`./data`). Para MySQL:
crie o banco `baozistore` e rode `mvn spring-boot:run -Dspring-boot.run.profiles=mysql`
(ajuste usuario/senha em `application-mysql.properties`).

## Endpoints (clientes, produtos, pedidos)
POST /{recurso}, GET /{recurso}, GET /{recurso}/{id}, PUT /{recurso}/{id}, DELETE /{recurso}/{id}

Pedido: `{"cliente":{"id":1},"produto":{"id":1},"quantidade":3}`

A colecao do Postman esta em `postman/` e os prints e o PDF do trabalho em `docs/`.
