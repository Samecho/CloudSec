SELECT product_id,
	CONCAT(warehouse_letter, warehouse_num_id) AS warehouse, 
	store,
	price,
	cost,
 	date_sold
	FROM products;