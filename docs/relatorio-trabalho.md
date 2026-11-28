# Baozi Store — API REST

**Aluno:** Gabriel Henrique  
**RU:** 5171475  
**Disciplina:** Desenvolvimento Web Back-End  
**Tecnologias:** Java 17, Spring Boot, Spring Data JPA e H2

## 1. Descrição do estudo de caso

A Baozi Store é uma pequena loja que vende pãozinho chinês por unidade. Para organizar as vendas, foi desenvolvido um sistema simples para controlar clientes, produtos e pedidos.

O cliente Gabriel Henrique RU 5171475 foi cadastrado no sistema. A loja vende o produto Pãozinho chinês pelo valor de R$ 8,50 a unidade. Em um determinado momento, esse cliente realizou um pedido de 2 unidades. O sistema registra o cliente, o produto comprado e a quantidade solicitada.

## 2. Diagrama de caso de uso

O ator principal é o Usuário da API. Ele pode criar, listar, consultar por ID e excluir clientes, produtos e pedidos.

Inserir a imagem [`diagrama-caso-de-uso.svg`](diagrama-caso-de-uso.svg).

## 3. Especificação da API

Os dados são enviados e recebidos em JSON. O pedido referencia cliente e produto por seus identificadores.

| Entidade | Campos |
|---|---|
| Cliente | `id` (Long), `nome` (String), `clienteDesde` (LocalDate) |
| Produto | `id` (Long), `nome` (String), `preco` (BigDecimal), `estoque` (Boolean) |
| Pedido | `id` (Long), `clienteId` (Long), `produtoId` (Long), `quantidade` (Integer) |

| Método | Endpoint | Operação |
|---|---|---|
| POST | `/api/clientes` | Cadastrar cliente |
| GET | `/api/clientes` | Listar clientes |
| GET | `/api/clientes/{id}` | Consultar cliente por ID |
| DELETE | `/api/clientes/{id}` | Excluir cliente |
| POST | `/api/produtos` | Cadastrar produto |
| GET | `/api/produtos` | Listar produtos |
| GET | `/api/produtos/{id}` | Consultar produto por ID |
| DELETE | `/api/produtos/{id}` | Excluir produto |
| POST | `/api/pedidos` | Registrar pedido |
| GET | `/api/pedidos` | Listar pedidos |
| GET | `/api/pedidos/{id}` | Consultar pedido por ID |
| DELETE | `/api/pedidos/{id}` | Excluir pedido |

## 4. Evidências do Postman

Inserir capturas mostrando as respostas de sucesso para POST de cliente, produto e pedido; GET geral de cada entidade; GET por ID de cada entidade; e DELETE de cada entidade. Os prints devem mostrar as informações do caso de uso, especialmente o nome/RU do cliente, o nome e preço do produto e a quantidade pedida.

## 5. Repositório

Inserir aqui o link do repositório GitHub ou equivalente após publicar o projeto.
