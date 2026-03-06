
CREATE TABLE call_records (
    id SERIAL PRIMARY KEY,
    customer_phone VARCHAR(15),
    channel VARCHAR(20),
    transcript TEXT,
    intent VARCHAR(50),
    outcome VARCHAR(20),
    confidence FLOAT CHECK (confidence >=0 AND confidence <=1),
    csat_score INT CHECK (csat_score BETWEEN 1 AND 5),
    timestamp TIMESTAMP,
    duration INT
);

CREATE INDEX idx_phone ON call_records(customer_phone);
CREATE INDEX idx_timestamp ON call_records(timestamp);
