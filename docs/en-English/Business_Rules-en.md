# Table of Contents
1. [Introduction](#1-introduction)
2. [General Rules](#2-general-rules)
3. [Rules by Entity](#3-rules-by-entity)
4. [Cross-Cutting Rules](#4-cross-cutting-rules)
5. [Special Cases](#5-special-cases)
6. [Future Rules](#6-future-rules)

---

## 1. Introduction

This document describes the functional rules that govern the system's behavior. These rules represent the business logic and are independent of the technology used to implement them.

### Rule numbering convention:

To make it easier to track rules throughout the document and to reference them from other documentation files, each rule follows a unique numbering scheme made up of two letters, a hyphen (-), and a 3-digit number, e.g. **GR-001**. The letters correspond to the rule category (General, Entity, Cross-cutting, etc.), the hyphen is a separator, and the 3 digits are a unique number, incremented by 1 for each rule within its category.

The rule categories and their abbreviations are:
* **General Rules**: GR (General Rules)
* **Entity Rules**: ER (Entity Rules)
* **Cross-Cutting Rules**: TR (Transversal Rules)
* **Special Cases**: SC (Special Cases)
* **Future Rules**: FR (Future Rules)

> **Note on entity names:** The codebase, database, and most of the project's internal artifacts are written in Spanish. To keep this English documentation consistent with the actual implementation, entity names are **kept in Spanish** throughout this document (e.g. `Compania`, `Preventista`, `Pedido`) rather than translated to `Company`, `Salesperson`, `Order`, etc. An English gloss is given in parentheses the first time each entity is introduced, purely as a reading aid.

---

## 2. General Rules

Rules that apply to the entire system.

**GR-001**: All prices are stored in local currency.

**GR-002**: Dates are recorded using local time.

---

## 3. Rules by Entity

### Compania (Company)

Entity representing the company that supplies products. It can have several [marcas](#marca) (brands) and [preventistas](#preventista) (sales reps) working for it.

**ER-001**: The name is required.

**ER-002**: The name must be unique.

> **Note on the entity name:** Since database engines and other technologies often have trouble handling the letter "Ñ", the entity **"Compañía"** is written (or has already been written) as **Compania** in the code, the database, and other related places. This English documentation follows the same convention and always refers to it as **Compania**.

---

### Marca (Brand)

Represents a set of products that belong to the same brand.
It must belong to a [compania](#compania-company) and can have several [productos](#producto) (products) associated with it.

**ER-003**: The name is required.

**ER-004**: The name must be unique.

**ER-005**: The description is optional.

---

### Producto (Product)

Represents a physical product that is ordered from a supplier and sold in the store. It belongs to a [marca](#marca-brand) and can have several [etiquetas](#etiqueta) (tags) associated with it.

**ER-006**: The name is required.

**ER-007**: The name must be unique.

**ER-008**: Stock can never be negative.

**ER-009**: A product with zero stock cannot be sold.

**ER-010**: The unit of measure is required.
* It can be: **Gramos (Grams)**, **Kilogramos (Kilograms)**, **Libras (Pounds)**, **Litros (Liters)**, **Mililitros (Milliliters)**, **Unidades (Units)**, **Docenas (Dozens)**, and **Paquetes (Packages)**.
* If the user does not choose a unit of measure, **Unidades** is assigned by default.

**ER-011**: The purchase price is required.

**ER-012**: The purchase price cannot be negative.

**ER-013**: The sale price is required.

* If the user does not specify a sale price, a default sale price is assigned, equal to the purchase price plus a 10% profit margin.

**ER-014**: The VAT (IVA) percentage is optional.

**ER-015**: The VAT (IVA) percentage cannot be negative.

---

### Preventista (Sales Rep)

A person who works for a company (**Compania**) and is responsible for offering that company's [productos](#producto-product) to local stores. Must belong to a [Compania](#compania-company).

**ER-016**: The name is required.

**ER-017**: The phone number is optional.

---

### Pedido (Purchase Order)

A request made to the **preventista** to purchase products. In physical terms, it is equivalent to an invoice or a delivery note. It must be linked to a [Preventista](#preventista-sales-rep).

**ER-018**: The order date is initially the date it was created.

**ER-019**: The date can be modified.

**ER-020**: The order status can be: **Pendiente por hacer (Pending)**, **En camino (In transit)**, **Recibido (Received)**, **Rechazado (Rejected)**, **No entregado (Not delivered)**.

**ER-021**: The initial status of the order is **Pendiente por hacer (Pending)**.

**ER-022**: An order can be modified as many times as the user wants as long as it has not been marked as **Recibido (Received)**. Once marked as Received, editing is no longer allowed.

>* **Pendiente por hacer (Pending)**: Registered in the system, but the order has not yet been placed with the preventista.
>* **En camino (In transit)**: The order has been placed with the preventista.
>* **Recibido (Received)**: The order successfully arrived at the store.
>* **Rechazado (Rejected)**: The order was rejected by the shopkeeper (user).
>* **No entregado (Not delivered)**: The order never arrived at the store.

**ER-023**: The subtotal is calculated automatically as the sum of the total of each line (**Productos**) before taxes.

**ER-024**: Taxes are calculated automatically as the sum of the VAT amount on each order detail line.

**ER-025**: The total is calculated automatically as the sum of the subtotal and the taxes.

### Detalle Pedido (Order Detail)

Represents a **producto** line within a **pedido**. It must be associated with a [pedido](#pedido-purchase-order) and a [producto](#producto-product).

**ER-026**: An order detail cannot exist without a [pedido](#pedido-purchase-order).
> A pedido represents an invoice; an order detail represents a line of that document. It makes no sense for it to exist without an order.

**ER-027**: An order detail can exist without a [producto](#producto-product).
* It is required that the order detail be linked to a **producto** at the moment it is created.
> If a product is deleted, the order detail must be unlinked from it so that the order still keeps its details as they were.

**ER-028**: The quantity must be greater than 0.

**ER-029**: The default unit price is the product's **purchase price**, but it can be modified.

**ER-030**: The subtotal is calculated automatically as the result of multiplying the quantity by the unit price.

**ER-031**: The VAT (IVA) percentage is optional.

**ER-032**: The VAT (IVA) percentage cannot be negative.

**ER-033**: The VAT amount is calculated automatically as the result of applying the VAT percentage to the subtotal (e.g.: 100 * 0.12 = 12).

**ER-034**: The line total is calculated automatically as the sum of the subtotal and the VAT amount.

---

### Etiqueta (Tag)

A way to categorize one or more [productos](#producto-product).

**ER-035**: The name is required.

**ER-036**: The name must be unique.

**ER-037**: The description is optional.

**ER-038**: The color is required and must be a valid hexadecimal code.
* By default, the code is white (#ffffff or #FFFFFF).

---

### Oferta (Offer)

A temporary event that affects products, whether through discounts, giving away free products, or another promotional action. It can be applied directly to [productos](#producto-product), or indirectly through one or more [marcas](#marca-brand), one or more [etiquetas](#etiqueta-tag), or one or more [companias](#compania-company).

**ER-039**: The name is required.

**ER-040**: The name must be unique.

**ER-041**: The description is optional.

**ER-042**: The offer type is required.
* The offer type can be **Descuento (Discount)** or **Combo**.

**ER-043**: The discount value is optional.

**ER-044**: The discount value cannot be negative.

> **Discount value** is a percentage.

**ER-045**: The minimum quantity is optional.

**ER-046**: The minimum quantity cannot be negative.

> This is the minimum quantity needed to trigger the offer.

**ER-047**: The free/gift product is optional.

**ER-048**: The free/gift product must reference a product.

> **Discount value**, **minimum quantity**, and **gift product** are all optional to allow flexibility when creating offers.

**ER-049**: The start date is required.

**ER-050**: The end date is required.

**ER-051**: The end date must be greater than or equal to the start date.

**ER-052**: The same offer cannot take effect twice on the same product (e.g.: Offer 1 is applied directly to Product A and to Brand X, but Product A belongs to Brand X — the offer only counts once).

---

### Cliente (Customer)

A person who buys products at the store.

**ER-053**: The name is required.

**ER-054**: The phone number is optional.

---

### Venta (Sale)

Records a commercial transaction between the store and a customer. It supports different payment methods and can generate [deudas](#deuda-debt) (debts) when necessary.
Must be associated with a [cliente](#cliente-customer).

**ER-055**: A sale cannot be modified, since it represents a transaction that has already taken place.
* To modify a sale, it must be **voided** and a new one created.
> **Voiding** means deleting the sale and its details in order to revert its effects on inventory (stock).
> **Deleting** the sale does not affect stock.

**ER-056**: The sale date corresponds to the date the sale was recorded.

* The sale date can be modified.

**ER-057**: The payment method is required.

**ER-058**: The payment method can be **Efectivo (Cash)**, **Digital**, **Mixto (Mixed)**, or **Fiado (On credit)**. Choosing **Fiado** generates a [deuda](#deuda-debt).
* The default is **Efectivo (Cash)**.

> If a **deuda** is generated, a [deuda](#deuda-debt) will be created or updated under the [cliente's](#cliente-customer) name. <br>
> ***Suggestion for the user:** If the customer cannot pay the full amount, it is recommended to choose **Fiado** so that a debt is generated in their name, and then subtract the amount paid from that debt.*

**ER-059**: The total is calculated automatically as the sum of the total of each [detalle venta](#detalle-venta-sale-detail) line.

### Detalle Venta (Sale Detail)

Represents a **producto** line within a **venta**. It must be associated with a [venta](#venta-sale) and a [producto](#producto-product).

**ER-060**: A sale detail cannot exist without a [venta](#venta-sale).

> If the sale is deleted, there is no reason to keep its details.

**ER-061**: A sale detail can exist without a [producto](#producto-product).

* It is required that the sale detail be linked to a **producto** at the moment it is created.

> A sale detail is allowed to exist without a product (after the product has been deleted) in order to preserve the historical sales record in case a product is removed.

**ER-062**: The quantity must be greater than 0.

**ER-063**: The default sale price is the product's **sale price**, but it can be modified.

**ER-064**: The manual discount is optional.

**ER-065**: The manual discount cannot be negative.

**ER-066**: The subtotal is calculated automatically as the result of multiplying the quantity by the sale price, and then subtracting the manual discount.

**ER-067**: The subtotal cannot be negative.

---

### Deuda (Debt)

Records an amount that a customer owes to the store. Must be associated with a [cliente](#cliente-customer).

**ER-068**: It is generated when a [venta](#venta-sale) is made using **fiado (on-credit)** payment.

**ER-069**: The outstanding balance can never be negative.

**ER-070**: A paid-off debt (outstanding balance of 0) automatically changes status.

**ER-071**: A **cliente** can only have one **deuda**. Every time a debt is generated (an **on-credit sale**), its amount is added to the existing debt, or a new debt is created if one does not already exist.

---

## 4. Cross-Cutting Rules

Rules that involve multiple entities.

### To be defined.

* Recording a sale decreases stock.
* Cancelling an order does not modify inventory.
* An expired offer automatically stops applying.

> Note: *These rules may already exist as Entity Rules, so it is necessary to evaluate whether to change or keep them.*

---

## 5. Special Cases

Exceptional cases that require special handling.

### To be defined

* What happens if a product has no brand?
* What happens if an offer applies both by brand and by tag?
* What happens if a customer has multiple debts?

> Note: *These rules may already exist as Entity Rules, so it is necessary to evaluate whether to change or keep them.*

---

## 6. Future Rules

Rules that are not yet implemented, but are planned.

* Block sales when stock is insufficient.
* Support stackable promotions.
* Allow the user to choose between offers of different types.

---
