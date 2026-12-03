# Architecture

The Next.js dashboard calls the FastAPI scenario and dataset endpoints. The bundled CSV is a reproducible synthetic dataset. The question endpoint retrieves aggregate facts by topic and abstains for unsupported topics. It uses deterministic extraction and no external model. The chart shows absolute magnitude, while signed values appear above it. The exported CSV contains the current scenario metrics.
