# --- STAGE 1: Builder ---
FROM python:3.11-alpine AS builder

WORKDIR /build

# Install build tools for C-extensions (if your algorithm uses numpy/pandas)
RUN apk add --no-cache gcc musl-dev libffi-dev

# Copy and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/dist -r requirements.txt

# --- STAGE 2: Runtime ---
FROM python:3.11-alpine

# Security: Set up a non-root user
RUN adduser -D dispatch_user
WORKDIR /app

# Copy only the installed libraries from builder
COPY --from=builder /dist /usr/local
# Copy your algorithm script
COPY . .

# Security: Change ownership to the non-root user
RUN chown -R dispatch_user:dispatch_user /app
USER dispatch_user

# Run the algorithm
CMD ["python", "main.py"]