# Entity relationship diagram

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--o{ ORDER_ITEMS : contains
    PRODUCTS ||--o{ ORDER_ITEMS : "appears in"
    ORDERS ||--o{ PAYMENTS : "paid by"
    ORDERS ||--o{ REVIEWS : receives
    CUSTOMERS {
        text customer_id PK
        text customer_unique_id
        text city
        text state
    }
    ORDERS {
        text order_id PK
        text customer_id FK
        text status
        datetime purchased_at
        datetime delivered_at
        datetime estimated_at
    }
    ORDER_ITEMS {
        text order_id PK, FK
        int order_item_id PK
        text product_id FK
        text seller_id
        real price
        real freight_value
    }
    PRODUCTS {
        text product_id PK
        text category
    }
    PAYMENTS {
        text order_id PK, FK
        int payment_sequential PK
        text payment_type
        int installments
        real payment_value
    }
    REVIEWS {
        text review_id PK
        text order_id PK, FK
        int score
    }
```
