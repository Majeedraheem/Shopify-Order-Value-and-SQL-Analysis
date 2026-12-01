-- Count order IDs, so a shipper with no orders returns zero.
SELECT s.ShipperID, s.ShipperName, COUNT(o.OrderID) AS order_count
FROM Shippers AS s
LEFT JOIN Orders AS o ON o.ShipperID = s.ShipperID
WHERE LOWER(s.ShipperName) = 'speedy express'
GROUP BY s.ShipperID, s.ShipperName;

-- Group by employee ID so a shared last name cannot merge employees.
SELECT e.EmployeeID, e.LastName, COUNT(o.OrderID) AS order_count
FROM Employees AS e
JOIN Orders AS o ON o.EmployeeID = e.EmployeeID
GROUP BY e.EmployeeID, e.LastName
ORDER BY order_count DESC, e.EmployeeID
LIMIT 1;

-- Sum units rather than counting order lines. Group by product ID.
SELECT p.ProductID, p.ProductName, SUM(d.Quantity) AS units_ordered
FROM OrderDetails AS d
JOIN Products AS p ON p.ProductID = d.ProductID
JOIN Orders AS o ON o.OrderID = d.OrderID
JOIN Customers AS c ON c.CustomerID = o.CustomerID
WHERE c.Country = 'Germany'
GROUP BY p.ProductID, p.ProductName
ORDER BY units_ordered DESC, p.ProductID
LIMIT 1;
