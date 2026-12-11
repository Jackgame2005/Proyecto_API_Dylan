USE iec_n2_c2_api;

CREATE USER 'iec_n2_c2_api'@'localhost' IDENTIFIED BY 'iecn2c2api';

GRANT ALL PRIVILEGES ON iec_n2_c2_api.* TO 'iec_n2_c2_api'@'localhost';

FLUSH PRIVILEGES;