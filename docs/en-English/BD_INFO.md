[Back to README](../../README.md)

---
# 📘 PorvenirMGT Database Structure

---
## TABLE OF CONTENTS

1. [Identified main entities](#1-identified-main-entities)
2. [Relationships between entities](#2-relationships-between-entities)
3. [Associative entities](#3-associative-entities)
4. [Main attributes (General summary)](#4-main-attributes-general-summary)
5. [Design rules or decisions](#5-design-rules-or-decisions)

---

## 1. Identified main entities

| Entity | Brief description |
|--------|-------------------|
| **Producto** | A good or item that is sold or ordered. |
| **Etiqueta** | Product classification (household, cleaning, grocery, etc.). |
| **Marca** | Identifies the product's brand. |
| **Compañía** | Company that owns one or more brands. |
| **Preventista** | Person who serves the store on behalf of a company. |
| **Pedido** | Purchase request made to a sales representative. |
| **Cliente** | Person who purchases from the store. |
| **Venta** | Sales transaction with a customer. |
| **Deuda** | Record of the customer's outstanding payments. |
| **Oferta** | Temporary promotion or discount applied to one or more products. |

> **Note:** Entity names are kept in Spanish because they correspond directly to the names used in the project's code and data model.

---

## 2. Relationships between entities

### Compañía - Marca
- A **Compañía** can have multiple **Marca** records (1:N).

### Marca - Producto
- A **Marca** can have multiple **Producto** records (1:N).

### Producto - Etiqueta
- A **Producto** can have multiple **Etiqueta** records, and an **Etiqueta** can apply to multiple **Producto** records (N:M).

**Notes:** This relationship uses an associative entity, **ProductoEtiqueta**.
Inactive labels maintain their relationship with products but are not displayed for those products.

### Oferta - Producto
- An **Oferta** can apply to one or more **Producto** records, and multiple **Producto** records can have one or more **Oferta** records applied to them (N:M).

### Oferta - Etiqueta
- An **Oferta** can apply to one or more **Etiqueta** records, and **Etiqueta** records can have one or more **Oferta** records (N:M).

### Oferta - Marca
- An **Oferta** can apply to one or more **Marca** records, and **Marca** records can have one or more **Oferta** records (N:M).

### Oferta - Compañía
- An **Oferta** can apply to one or more **Compañía** records, and **Compañía** records can have one or more **Oferta** records (N:M).

### Compañía - Preventista
- A **Compañía** has multiple **Preventista** records (1:N).

### Preventista - Pedido
- A **Preventista** can receive one or more **Pedido** records.

### Pedido - Producto
- A **Pedido** can contain one or more **Producto** records, and a **Producto** can appear in multiple **Pedido** records (N:M).

**Notes:** This relationship has an associative entity: **DetallePedido**.

### Cliente - Venta
- A **Cliente** can make multiple purchases (**Venta** records) (1:N).

### Venta - Producto
- A **Venta** can register one or more **Producto** records, and a **Producto** can be sold multiple times (N:M).

**Notes:** The associative entity **DetalleVenta** represents this relationship and contains *cantidad*, *precio_uni*, and *descuento_manual* as attributes.

### Cliente - Deuda
- A **Cliente** can incur a **Deuda** only if they do not pay the full purchase amount, while each **Deuda** belongs to a single **Cliente** (0:1).

**General notes:** N:M relationships are represented as **associative entities** whenever they contain additional attributes.
Otherwise, the relationship is represented by an intermediate table without additional attributes.

---

## 3. Associative entities

| Entity | Brief description |
|--------|-------------------|
| **DetallePedido** | Association between Pedido and Producto. |
| **ProductoEtiqueta** | Associative entity between Producto and Etiqueta. |
| **DetalleVenta** | Relationship between Venta and Producto. |

## 4. Main attributes (General summary)

**Compañía:** id_compañia, nombre <br>
**Marca:** id_marca, nombre, descripcion, id_compañia <br>
**Producto:** id_producto, nombre, cantidad_stock, unidad_medida, precio_compra, precio_venta, porcentaje_iva, id_marca. <br>
**Etiqueta:** id_etiqueta, nombre_etiqueta, descricion_etiqueta, color_hex. <br>
**ProductoEtiqueta:** id_producto, id_etiqueta, estado. <br>
**Oferta:** id_oferta, nombre, descripcion, tipo_oferta, valor_descuento, cantidad_minima, producto_regalo, fecha_inicio, fecha_fin, estado.<br>
**Preventista:** id_preventista, nombre, telefono, id_compañia <br>
**Pedido:** id_pedido, fecha_pedido, estado, subtotal, impuestos, total, id_preventista <br>
**DetallePedido:** id_pedido, id_producto, cantidad, precio_unitario, iva_porcentaje, iva_valor, subtotal_linea, total_linea. <br>
**Cliente:** id_cliente, nombre, telefono <br>
**Venta:** id_venta, fecha, medio_pago, total, id_cliente <br>
**DetalleVenta:** id_venta, id_producto, precio_venta, cantidad, subtotal, descuento_manual. <br>
**Deuda:** id_deuda, id_cliente, saldo_pendiente, estado <br>

---

## 5. Design rules or decisions

* N:M relationships are converted into **associative entities** when they store their own data (for example, DetallePedido).
* 1:N relationships allow `NULL` when the record can be optional (for example, a product without a brand).
* If the user does not select a brand or company, the system will display "Desconocido".
* `ON DELETE CASCADE` and `ON UPDATE CASCADE` are applied to foreign keys to maintain referential integrity.
