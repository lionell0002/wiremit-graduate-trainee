--FINDING PENDING TRANSFER OLDER THAN ONE HOUR
select 
	t.id as transfer_id,
	c.name as customer_name,
	r.name as recipient_name,
	t.amount,
	t.fee,
	t.total,
	t.status,
	t.created_at
from transfers t
join customers c on t.customer_id = c.id
join recipients r on t.recipient_id = r.id
where t.status = 'PENDING'
and t.created_at < NOW() - INTERVAL '1 hour'
order by t.created_at ASC;

--TOTAL AMOUNT AND FEES PER CUSTOMER THS MONTH, ORDERED FROM HIGHEST TO LOWEST
select
	c.id as customer_id,
	c.name as customer_name,
	sum(t.amount) as total_amount,
	sum(t.fee) as total_fee
from transfers t
join customers c on t.customer_id = c.id
where t.created_at >= DATE_TRUNC('month', CURRENT_DATE)
group by c.id, c.name
order by total_amount DESC;

--FIND CUSTOMERS WHO HAVE NEVER MADE A TRANSFER
select
	c.id as customer_id,
	c.name as customer_name,
	c.email
from customers c
left join transfers t on c.id = t.customer_id
where t.id IS NULL;