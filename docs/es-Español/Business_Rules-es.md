# Índice
1. [Introducción](#1-introducción)
2. [Reglas generales](#2-reglas-generales)
3. [Reglas por entidad](#3-reglas-por-entidad)
4. [Reglas transversales](#4-reglas-transversales)
5. [Casos especiales](#5-casos-especiales)
6. [Futuras reglas](#6-futuras-reglas)

<!--- 
Este documento presenta discrepancias con DB_INFO, a continuacion se listan:

#Discrepancias detectadas entre `BD_INFO.md` y `Business_Rules-es.md`

* restrict en marca.id_compania y producto.id_marca: Es una decisión defensiva de integridad referencial, pero en Business_Rules-es.md no hay una regla explícita que prohíba borrar compañías/marcas con esa semántica (y en BD_INFO.md la sección 5 habla de ON DELETE CASCADE en claves foráneas).
Esto lleva a otra acción: Evaluar la nulabilidad de entidades como "marca" y "compania", ya que se habia planteado dicha posibilidad en DB_Info, y en el caso de la entidad "compania", su principal funcion es la de aplicar ofertas a productos.

* Omitir ON UPDATE CASCADE: No viene de Business_Rules-es.md; simplemente quedó fuera de la traducción a DBML (en BD_INFO.md sí se menciona, aunque con IDs numéricos autoincrementales importa menos).

--->.
---

## 1. Introducción

Este documento describe las reglas funcionales que rigen el comportamiento del sistema. Estas reglas representan la lógica del negocio y son independientes de la tecnología utilizada para implementarlas.

<!---
NOTA: Por ahora, la numeracion de las reglas quedará de lado, pues lo considero innecesario en el momento. No descarto su uso en el futuro.  
### Definición de numeración de las reglas:

Con el proposito de permitir un mejor seguimiento de las reglas a lo largo del documento y dar la posibilidad de referenciarlas en otros archivos de la documentación, las reglas seguiran una numeración unica compuesta por dos letras, guión (-) y un numero de 3 digitos, ej: **GR-001**. Las letras corresponden al tipo de regla (Regla general, por entidad, transversal, etc), el guion es un separador y los 3 digitos corresponden a un numero unico, incrementado en 1 por cada regla de su categoria. --->

Las reglas están agrupadas en categorias, cuyas abreviaciones (en caso de usarse) serían las siguientes:

* **Reglas generales**: GR (General Rules)
* **Reglas por entidad**: ER (Entity Rules)
* **Reglas transversales**: TR (Transversal Rules)
* **Casos especiales**: SC (Special Cases)
* **Futuras reglas**: FR (Future Rules)

---

## 2. Reglas generales

Reglas que aplican a todo el sistema.

* Todos los precios se almacenan en moneda local.

* Las fechas se registran en horario local.

---


## 3. Reglas por entidad

### Compañía 

Entidad que representa a la empresa proveedora de productos. Puede tener varias [marcas](#marca) y [preventistas](#preventista) a su servicio.

#### *Nombre*
* Es obligatorio.
* Es único.

>***Nota para la versión en español:** Dado a que los motores de bases de datos y otras tecnologias suelen tener problemas con el manejo de la "Ñ", la entidad **"Compañía"** será escrita (o ya ha sido escrita) como **Compania** en el código, la base de datos y otros apartados relacionados, aunque en la documentación en español (como el presente archivo) puede variar entre usar o no la ñ.*

---

### Marca         
Representa un conjunto de productos que pertenecen a una misma marca.
Debe pertenecer a una [compania](#compania) y puede tener varios [productos](#producto) asociados.

#### *Nombre*
* Es obligatorio.
* Debe ser único.

#### *Descripción*
* Es opcional.

---
### Producto

Representa un producto físico que es solicitado a un proveedor y vendido en la tienda. Pertenece a una  [marca](#marca) y puede tener varias [etiquetas](#etiqueta) asociadas.

#### *Nombre*
* Es obligatorio.
* Debe ser único.

#### *Cantidad en Stock*
* Nunca puede ser negativo.
* Con stock en cero no puede venderse.

#### *Unidad de medida*
* Es obligatoria.
* Puede ser: **Gramos**, **Kilogramos**, **Libras**, **Litros**, **Mililitros**, **Unidades**, **Docenas** y **Paquetes**.
* Si el usuario no escoge la unidad de medida, se le asignará por defecto **Unidades**.

#### *Precio de compra*
* Es obligatorio.
* No puede ser negativo.

#### *Precio de venta*
* Es opcional. Si no se especifica, se le asignará por defecto un precio de venta equivalente al precio de compra más un 10%.

#### *Porcentaje de IVA*
* Es opcional. 
* No puede ser negativo.

---

### Preventista  

Una persona que trabaja para una empresa (**Compañía**) y que se dedica a ofrecer los [productos](#producto) de la **Compañía** a la que pertence a las tiendas locales. Debe pertenecer a una [Compañia](#compania).

#### *Nombre*
* Es obligatorio.

#### *Teléfono*
* Es opcional.

---

### Pedido 

Solicitud que se realiza al **preventista** para la compra de productos. A nivel fisico, seria equivalente a una Factura o una nota de remisión. Debe estar ligado a un [Preventista](#preventista)


#### *Fecha de pedido*
* Es inicialmente la fecha de creación del pedido.
* Puede ser modificada.

#### *Estado*
* Puede ser: **Pendiente por hacer**, **En camino**, **Recibido**, **Rechazado**, **No entregado**.
* Es inicialmente **Pendiente por hacer**.

* Un pedido puede ser modificado cuantas veces el usuario desee siempre y cuando no haya sido marcado como **Recibido**. Una vez marcado como Recibido, no se permitirá su edición. Si va a ser marcado como **Recibido**, debe advertirse.

>* **Pendiente por hacer**: Registrado en el sistema, pero aun no se le ha hecho el pedido al preventista.
>* **En camino**: Se le ha hecho el pedido al preventista.
>* **Recibido**: El pedido llegó exitosamente a la tienda.
>* **Rechazado**: El pedido ha sido rechazado por el tendero (usuario).
>* **No entregado**: El pedido nunca llegó a la tienda. 

#### *Subtotal*
* Se calcula automaticamente como la suma del total de cada linea (**Productos**) antes de impuestos.
* No puede ser modificado directamente.

#### *Impuestos*
* Se calcula automaticamente como la suma del valor del IVA presente en cada linea de detalles del pedido.
* No puede ser modificado directamente.

#### *Total*
* Se calcula automaticamente como la suma del subtotal y los impuestos.
* No puede ser modificado directamente. 


### Detalle Pedido

Representa una linea de **producto** dentro de un **pedido**. Debe estar asociado a un [pedido](#pedido) y a un [producto](#producto)


#### *Pedido*
* No puede existir sin un [pedido](#pedido).
> Un pedido representa una factura, un detalle de pedido representa una linea de ese documento, no tiene sentido que exista sin un pedido.

#### *Producto*
* Puede existir sin un [producto](#producto).
* Debe estar ligado a un **producto** al momento de ser creado.
> Si un producto es eliminado, el detalle del pedido debe ser desvinculado de este para que de esta forma el pedido siga conservando sus detalles tal cual, asi parezca que apunta a un producto "inexistente".

#### *Cantidad*
* Debe ser mayor a 0.

#### *Precio unitario*
* Por defecto es el **precio de compra** del producto, pero puede ser modificado.

#### *Subtotal*
* Se calcula automaticamente como el resultado de multiplicar la cantidad por el precio unitario.
* No puede ser modificado directamente.

#### *Porcentaje de IVA*
* Es opcional. 
* No puede ser negativo.

#### *Valor del IVA*
* Se calcula automaticamente como el resultado de aplicar el porcentaje de IVA al subtotal (Ej: 100 * 0.12 = 12).
* No puede ser modificado directamente.

#### *Total de la línea*
* Se calcula automaticamente como la suma entre el subtotal y el valor del IVA.
* No puede ser modificado directamente.

---

### Etiqueta 

Es una forma de categorizar uno o varios [productos](#producto).

#### *Nombre*
* Es obligatorio.
* Debe ser único.

#### *Descripción*
* Es opcional.

#### *Color*
* Es obligatorio y debe ser un código hexadecimal válido.
* Por defecto, será blanco ( #ffffff o #FFFFFF)

---

### Oferta

Es un evento temporal que afecta a los productos, ya sea por medio de descuentos, regalando productos u otra acción promocional. Se puede aplicar directamente a los [productos](#producto) o indirectamente por medio de: [marcas](#marca), [etiquetas](#etiqueta) y/o [compañías](#compañia), aplicando a una o varias. No son excluyentes entre sí, puede aplicarse a dos compañias simultaneamente, por ejemplo. Solo puede hacerse valer una oferta. 

* Una Oferta no puede tener efecto 2 veces en el mismo producto (Ej: Oferta 1 es aplicada directamente a Producto A y a Marca X, pero Producto A pertenece a Marca X, la oferta solo vale una vez).

#### *Nombre*
* Es obligatorio.
* Debe ser único.

#### *Descripción*
* Es opcional.

#### *Tipo de oferta*
* Es obligatorio
* Puede ser **Descuento** o **Combo**.

#### *Valor del descuento*
* Es opcional.
* No puede ser negativo.
> **Valor descuento** es en porcentaje.

#### *Cantidad mínima*
* Es opcional
* No puede ser negativa.
> Es la cantidad minima para activar la respectiva oferta.

#### *Producto regalo*
* Es opcional.
* Debe referenciar un producto.
> **Valor descuento**, **cantidad minima** y **producto regalo** son opcionales, pero debe seleccionarse obligatoriamente uno.

#### *Fecha de inicio*
* Es obligatoria.

#### *Fecha de fin*
* Es obligatoria.
* Debe ser el mismo dia de inicio o despues.

#### *Estado*
* Solo puede ser **Activa** o **inactiva**. 
* Su estado puede cambiarse manualmente y por medio de sus fechas.
> Si se cambia manualmente, se asumirá que la fecha de inicio es la fecha actual, y deberá especificarse fecha de fin. Si la fecha actual estaba entre la de la inicio y la de fin, se podrá alternar libremente de estado.  
---

### Cliente 

Persona que compra productos en la tienda.

#### *Nombre*
* Es obligatorio.
* Debe ser unico

#### *Teléfono*
* Es opcional.

--- 

### Venta

Registra una transacción comercial entre la tienda y un cliente. Permite manejar diferentes formas de pago y generar [deudas](#deuda) si es necesario.
Debe estar asociado a un [cliente](#cliente)

* Una Venta no puede ser modificada, pues representa una transacción ya realizada.
* Si se desea modificar una venta, se debe **anular** y crear una nueva.
> **Anular** implica borrar la venta y sus detalles para revertir sus cambios en el inventario (stock).
> **Eliminar** la venta no afecta el stock.

#### *Fecha*
* Inicialmente es la fecha de registro de la venta. 
* Puede ser modificada.

#### *Medio de pago*
* Es obligatorio.
* Puede ser **Efectivo**, **Digital**, **Mixto** o **Fiado**. Elegir **Fiado** generará una [deuda](#deuda).
* Por defecto será **Efectivo**

> Si se genera una **deuda**, se creará o se actualizará una [deuda](#deuda) a nombre del [cliente](#cliente). <br>
>***Sugerencia para el usuario**: Si el cliente no puede pagar todo, se recomienda escoger **Fiado** para que se genere una deuda a su nombre y restarle a esa deuda el monto pagado.*

#### *Total*
* Se calcula automaticamente como la suma del total de cada linea de [detalle venta](#detalle_venta).
* No se puede modificar directamente.

### Detalle venta

Representa una linea de **producto** dentro de una **venta**. Debe estar asociado a una [venta](#venta) y a un [producto](#producto)

#### *Venta*
* No puede existir sin una [venta](#venta).
> Si se elimina la venta, no tiene sentido conservar sus detalles.

#### *Producto*
* Puede existir sin un [producto](#producto).
* Debe estar ligado a un **producto** al momento de ser creado.
> Se permite que un detalle de venta exista sin un producto (despues de que este ultimo fuera eliminado) para preservar el registro histórico de ventas en caso de que un producto sea eliminado.

#### *Cantidad*
* Debe ser mayor a 0.
* Obligatoria.

#### *Precio de venta*
* Por defecto es el **precio de venta** del producto, pero puede ser modificado.

#### *Descuento manual*
* Es opcional.
* No puede ser negativo.

#### *Subtotal*
* Es calculado automaticamente como el resultado de multiplicar la cantidad por el precio de venta, posteriormente restandole el descuento manual.
* No puede ser negativo.

---

### Deuda

Es el registro de un monto que un cliente debe a la tienda. Debe estar asociada a un [cliente](#cliente).

* Una deuda se genera cuando una [venta](#venta) se realiza mediante pago **fiado**.¨

#### *Cliente*.
* Debe estar ligada a un cliente, y deja de existir si se elimina el cliente. 

* Un cliente solo puede tener una **deuda**. Cada vez que se genera una deuda (Una **venta fiada**), se le suma el monto de la venta a la deuda existente, o se crea la deuda si no existe.

#### *Saldo pendiente*
* Nunca puede ser negativo.

#### *Estado*
* Pagada (tener saldo pendiente de 0), cambia automáticamente de estado.

---

## 4. Reglas transversales

Reglas que involucran varias entidades.

### Por pensar.

* Registrar una venta disminuye el stock.
* Cancelar un pedido no modifica el inventario.
* Una oferta vencida deja de aplicarse automáticamente.

> Nota: *Estas reglas puede que ya existan como Reglas por Entidad, por lo que es necesario evaluar si se cambia o se mantiene*

---

## 5. Casos especiales

Casos excepcionales que requieran manejo especial.

### Por pensar

* ¿Qué pasa si un producto no tiene marca?
* ¿Qué ocurre si una oferta aplica tanto por marca como por etiqueta?
* ¿Qué sucede si un cliente tiene varias deudas?

> Nota: *Estas reglas puede que ya existan como Reglas por Entidad, por lo que es necesario evaluar si se cambia o se mantiene*

---

## 6. Futuras reglas

Reglas que no están implementadas aún, pero se tienen previstas.

* Bloquear ventas cuando el stock sea insuficiente.
* Aplicar promociones acumulables.
* Permitir al usuario eligir entre ofertas de diferente tipo

---

