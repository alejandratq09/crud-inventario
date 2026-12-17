CREATE TABLE IF NOT EXISTS productos (
  id SERIAL PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  descripcion TEXT,
  precio NUMERIC(12, 2) NOT NULL CHECK (precio > 0),
  cantidad INTEGER NOT NULL DEFAULT 0 CHECK (cantidad >= 0)
);
