-- Create Hospital Database Schema
-- Doctors Table Only

CREATE TABLE doctors (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    specialization VARCHAR(100) NOT NULL,
    license_number VARCHAR(50) UNIQUE NOT NULL,
    experience_years INTEGER,
    availability_status VARCHAR(20) DEFAULT 'available',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create Index for better performance
CREATE INDEX idx_doctors_email ON doctors(email);
CREATE INDEX idx_doctors_specialization ON doctors(specialization);
CREATE INDEX idx_doctors_status ON doctors(availability_status);

-- Sample Data
INSERT INTO doctors (first_name, last_name, email, phone, specialization, license_number, experience_years, availability_status) VALUES
('Dr. Sarah', 'Williams', 'sarah.williams@hospital.com', '9876543213', 'Cardiology', 'LIC001', 10, 'available'),
('Dr. Robert', 'Brown', 'robert.brown@hospital.com', '9876543214', 'Orthopedics', 'LIC002', 8, 'available'),
('Dr. Emily', 'Davis', 'emily.davis@hospital.com', '9876543215', 'Pediatrics', 'LIC003', 6, 'available'),
('Dr. James', 'Miller', 'james.miller@hospital.com', '9876543216', 'Neurology', 'LIC004', 12, 'available'),
('Dr. Lisa', 'Anderson', 'lisa.anderson@hospital.com', '9876543217', 'Dermatology', 'LIC005', 7, 'available');
