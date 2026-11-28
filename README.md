# Baozi Store API

API REST acadêmica para cadastro de clientes, produtos e pedidos, construída com Java 17, Spring Boot, Spring Data JPA e banco H2.

## Como executar

Instale Java 17 e Maven. Na pasta do projeto, execute:

```bash
mvn spring-boot:run
```

A API ficará disponível em `http://localhost:8080`. Os dados do H2 são persistidos localmente em `./data`.

Uma coleção Postman pronta está em [`baozi-store-postman.collection.json`](baozi-store-postman.collection.json). Importe-a no Postman, execute as pastas de cliente, produto e pedido em ordem e salve as capturas de POST, GET geral e GET por ID. Execute a pasta de exclusões por último, depois de tirar os prints.

O diagrama UML em SVG está em [`docs/diagrama-caso-de-uso.svg`](docs/diagrama-caso-de-uso.svg), e o roteiro do relatório está em [`docs/relatorio-trabalho.md`](docs/relatorio-trabalho.md).

## Endpoints

| Método | Caminho | Ação |
|---|---|---|
| POST | `/api/clientes` | Criar cliente |
| GET | `/api/clientes` | Listar clientes |
| GET | `/api/clientes/{id}` | Consultar cliente |
| DELETE | `/api/clientes/{id}` | Excluir cliente |
| POST | `/api/produtos` | Criar produto |
| GET | `/api/produtos` | Listar produtos |
| GET | `/api/produtos/{id}` | Consultar produto |
| DELETE | `/api/produtos/{id}` | Excluir produto |
| POST | `/api/pedidos` | Criar pedido usando `clienteId`, `produtoId` e `quantidade` |
| GET | `/api/pedidos` | Listar pedidos |
| GET | `/api/pedidos/{id}` | Consultar pedido |
| DELETE | `/api/pedidos/{id}` | Excluir pedido |

Os corpos e respostas usam JSON. Exemplo de cadastro:

```json
{"nome":"Seu Nome RU123456","clienteDesde":"2026-11-28"}
```

```json
{"nome":"Pãozinho chinês","preco":8.50,"estoque":true}
```

```json
{"clienteId":1,"produtoId":1,"quantidade":2}
```

O campo do cliente deve levar seu nome seguido do RU, como pede o enunciado. Troque o texto de exemplo pelos seus dados antes dos prints do Postman.
