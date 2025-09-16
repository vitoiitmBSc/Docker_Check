# Use Python 3.11 slim image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Make sure the Excel file is accessible
# Copy your Excel file explicitly if it's in a specific location
COPY SG_GEN_PARL.xlsx .

# Expose port
EXPOSE 8000

# Command to run the application
CMD ["uvicorn", "API_tutorial:app", "--host", "0.0.0.0", "--port", "8000"]