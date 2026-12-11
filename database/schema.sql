--WIREMIT TRANSFER SYSTEM: DATABASE SCHEMA

drop table if exists transfers;
drop table if exists recipients;
drop table if exists customers;

--CUSTOMERS TABLE
create table customers(
	id SERIAL PRIMARY KEY,
	name VARCHAR(100) NOT NULL,
	email VARCHAR(250) UNIQUE NOT NULL,
	created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

--RECIPIENTS TABLE
create table recipients(
	id 				SERIAL PRIMARY KEY,
	customer_id 	INT NOT NULL,
	name 			VARCHAR(100) NOT NULL,
	account_number 	VARCHAR(50) NOT NULL,
	created_at 		TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
	
	constraint fk_customer
		foreign key(customer_id)
		references customers(id)
		on delete cascade  --DELETES THE RECIPIENT IF THE CUSTOMER IS DELETED
);

create table transfers(
	id SERIAL PRIMARY KEY,
	customer_id INT NOT NULL,
	recipient_id INT NOT NULL,
	amount DECIMAL(10,2) NOT NULL,
	fee DECIMAL(10,2) NOT NULL,
	total DECIMAL(10,2) NOT NULL,
	status VARCHAR(15) NOT NULL DEFAULT 'PENDING'
		CHECK (status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED')), --ensures the status is always in 4 states

	created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,

	
	constraint fk_transfers_customer
		foreign key(customer_id)
		references customers(id),--CUSTOMER MUST EXIST
	constraint fk_transfers_recipient
		foreign key(recipient_id)
		references recipients(id),--RECIPIENT MUST EXIST

	--AMOUNT MUST BE BETWEEN 10 AND 1000
	constraint check_amount_range
		CHECK(amount >= 10.00 AND amount <= 1000.00),
	
	constraint check_fee_min
		CHECK(fee = GREATEST(
			ROUND(amount * 0.03, 2),2.00)
			),
	
	constraint check_total
		CHECK(total = amount + fee)
);

