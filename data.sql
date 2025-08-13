INSERT INTO Car (year, make, model, price) VALUES
(2021, "Nissian", "Altima", 300000)

INSERT INTO Car (year, make, model, price) VALUES
(2020, "Ford", "Explorer", 60000),
(2025, "Ford", "Bronco", 80000),
(2013, "Ford", "F-150", 25000),
(2001, "Ford", "Excurision", 8000);

INSERT INTO customers (first_name, last_name, email, phone) VALUES
('Sarah', 'Connor', 'sarah.connor@email.com', '555-1001'),
('Tim', 'Miller', 'tim.miller@email.com', '555-1002'),
('Lisa', 'Davis', 'lisa.davis@email.com', '555-1003'),
('David', 'Garcia', 'david.garcia@email.com', '555-1004'),
('Maria', 'Rodriguez', 'maria.rodriguez@email.com', '555-1005');

INSERT INTO mechanics (role, employee_number) VALUES
("Tech 1", 10001),
("Tech 2", 780),
("Tech 5", 300),
("Tech 4", 450),
("Tech 1" , 800);

INSERT INTO sales_invoice (salesperson_id, sale_date, customer_id, car_id) VALUES
(2000, '2025-08-12', 1, 3),
(0100, '2025-08-01', 2, 5),
(0100, '2025-08-02', 3, 2),
(5000, '2025-06-27', 4, 4),
(10000, '2025-08-12', 5, 1);

INSERT INTO Salesperson (first_name, last_name) VALUES
('Jane', 'Doe'),
('John', 'Smith'),
('Emily', 'Chen'),
('Michael', 'Jones'),
('Jessica', 'Lee');

INSERT INTO service_mechanics (service_tickets_id, mechanics_id) VALUES
(1, 10001),
(2, 780),
(3, 300),
(5, 450),
(4, 800);

INSERT INTO service_tickets (customer_id, price, car_id) VALUES
(2, 150, 3), 
(4, 75, 2), 
(1, 250, 1),
(5, 300, 4), 
(3, 100, 5);

