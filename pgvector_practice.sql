
-- 1. Enable the vector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- 2. Create a table with a vector(3) column
CREATE TABLE employee_vectors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    embedding VECTOR(3)
);

-- 3. Insert four rows
INSERT INTO employee_vectors (name, embedding)
VALUES
('Arun', '[1,2,3]'),
('Bala', '[1,2,4]'),
('Charan', '[2,2,3]'),
('Deepa', '[5,5,5]');

-- 4. Display all records
SELECT * FROM employee_vectors;

-- 5. Find the nearest vector to [1,2,3]
SELECT
    id,
    name,
    embedding,
    embedding <-> '[1,2,3]' AS distance
FROM employee_vectors
ORDER BY embedding <-> '[1,2,3]'
LIMIT 1;
