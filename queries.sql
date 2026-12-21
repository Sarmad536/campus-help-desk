-- Q1: Which devices need repair?
SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Repair';

-- Q2: How many devices of each type do we have?
SELECT device_type, COUNT(*) AS total FROM devices GROUP BY device_type ORDER BY total DESC;

-- Q3: Which active devices are assigned to a person (not a lab or store)?
SELECT device_id, device_type, assigned_to FROM devices
WHERE status = 'Active' AND assigned_to NOT IN ('Lab A', 'Store');
