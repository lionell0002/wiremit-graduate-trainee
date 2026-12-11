--Adding values for testing purposes
insert into customers (name, email) values 
('Lionel Dhlakama', 'lioneldhlakama@wiremit.com'),
('Donald Trump', 'trump@wiremit.com'),
('Elon Musk', 'elon@wiremit.com');

 insert into recipients(customer_id, name, account_number) values
 (1, 'Thor Thunder', 'ACC-111'),
 (1, 'Iron Man', 'ACC-123'),
 (2, 'Black Widow', 'ACC-504'),
 (3, 'Star Lord', 'ACC-676');


insert into transfers 
(customer_id, recipient_id, amount, fee, total, status, created_at) values
(1, 1, 100.00, 3.00, 103.00, 'PAID', NOW() - INTERVAL '2 days'),
(1, 2, 50.00, 2.00, 52.00, 'PENDING', NOW() - INTERVAL '3 hours'),
(2, 3, 1000.00, 30.00, 1030.00, 'PAID', NOW() - INTERVAL '1 day'),
(3, 4, 10.00, 2.00, 12.00, 'FAILED', NOW() - INTERVAL '5 hours'),
(1, 1, 66.67, 2.00, 68.67, 'CANCELLED', NOW() - INTERVAL '1 day'),
(2, 3, 200.00, 6.00, 206.00, 'PENDING', NOW() - INTERVAL '10 minutes'),
(3, 4, 500.00, 15.00, 515.00, 'PAID', NOW() - INTERVAL '2 days'),
(1, 1, 20.00, 2.00, 22.00, 'PENDING', NOW() - INTERVAL '2 hours'),
(2, 3, 150.00, 4.50, 154.50, 'FAILED', NOW() - INTERVAL '3 days'),
(3, 4, 300.00, 9.00, 309.00, 'PAID', NOW() - INTERVAL '4 days');